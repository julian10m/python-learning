from collections import namedtuple, ChainMap, defaultdict
import csv
import datetime
from datetime import timezone
import itertools

# STALE_DATE = datetime.datetime(2017, 3, 1, 0, 0, tzinfo=datetime.timezone.utc)
STALE_DATE = datetime.datetime(2017, 3, 1, 0, 0)

filenames = ("employment.csv", "personal_info.csv",
             "update_status.csv", "vehicles.csv")

class_names = ("Employment", "PersonalInfo", "UpdateStatus", "Vehicles")

merged_class_name = "MergedData"

if class_names:
    assert len(class_names) == len(
        filenames), "You must specify the name of the namedtuple class for each file"


def csv_parse(filename, *, delimeter=",", quotechar='"', include_header=False):
    with open(filename) as f:
        if not include_header:
            next(f)
        reader = csv.reader(f, delimiter=delimeter, quotechar=quotechar)
        yield from reader


def create_named_tuple_class(filename, class_name=None):
    file_data = csv_parse(filename, include_header=True)
    header = next(file_data)
    return namedtuple(class_name or filename.split(".")[0].capitalize(), header)


def type_line(val):
    try:
        return int(val)
    except ValueError:
        try:
            return datetime.datetime.strptime(val, "%Y-%m-%dT%H:%M:%SZ")
            # return datetime.datetime.fromisoformat(val).astimezone(timezone.utc)
        except ValueError:
            return str(val).strip() or "N/A"


def iter_file(filename, class_name=None):
    FileClass = create_named_tuple_class(filename, class_name=class_name)
    file_data = csv_parse(filename)
    for row in file_data:
        yield FileClass(*map(type_line, row))


def combined_iter(filenames, class_names=None):
    if class_names:
        iters = (iter_file(fname, nt_name)
                 for fname, nt_name in zip(filenames, class_names))
    else:
        iters = (iter_file(fname) for fname in filenames)
    zipped_iters = zip(*iters)
    zipped_row = next(zipped_iters)
    dict_sample = dict(ChainMap(*[row._asdict() for row in zipped_row]))
    MergedData = namedtuple(merged_class_name, dict_sample)
    yield MergedData(**dict_sample)
    for zipped_row in zipped_iters:
        yield MergedData(**dict(ChainMap(*[row._asdict() for row in zipped_row])))


def filtered_iter(filenames, class_names=None, key=None):
    key = key or (lambda x: x.last_updated >= STALE_DATE)
    combo_iter = combined_iter(filenames, class_names=class_names)
    yield from filter(key, combo_iter)


def sorted_data(filenames, class_names=None):
    data_per_make = defaultdict(dict)
    for data in filtered_iter(filenames, class_names=class_names):
        make = data.vehicle_make
        gender = data.gender
        data_per_make[gender][make] = data_per_make[gender].get(make, 0) + 1
    return {gender: sorted(data_per_make[gender].items(), key=lambda t: t[1], reverse=True)
            for gender in data_per_make}


if __name__ == "__main__":
    for fname, cname in zip(filenames, class_names):
        iter_ = iter_file(fname, class_name=cname)
        for row in itertools.islice(iter_, 5):
            print(row)

    for combined_row in itertools.islice(combined_iter(filenames), 5):
        print(combined_row)

    print(len(list(combined_iter(filenames))))
    print(len(list(filtered_iter(filenames))))
    print(sorted_data(filenames, class_names=class_names))
