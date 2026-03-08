from collections import namedtuple
from datetime import datetime
from functools import reduce


def data_loader(filename):
    def clean_header(header):
        return [x.replace(" ", "_") for x in header.strip().split(",")]

    def read_data(filename):
        with open(filename) as f:
            next(f)
            yield from f

    def string_joiner(acc, current):
        if current.endswith('"'):
            acc[-1] = ",".join((acc[-1], current))
        else:
            acc.append(current)
        return acc

    def type_line(item):
        idx, val = item
        if idx == 0 or idx == 5:
            return int(val)
        elif idx == 4:
            return datetime.strptime(val, "%m/%d/%Y")
        else:
            return str(val).strip() or "N/A"

    with open(filename) as f:
        header = next(f)
        ParkingTickets = namedtuple("ParkingTickets", clean_header(header))

    for line in read_data(filename):
        parsed_line = reduce(string_joiner, line.strip().split(","), [])
        typed_line = (type_line(item) for item in enumerate(parsed_line))
        yield ParkingTickets(*typed_line)


if __name__ == "__main__":
    filename = "nyc_parking_tickets_extract.csv"
    tickets_per_make = dict()
    data_gen = data_loader(filename)
    for ticket in data_gen:
        make = ticket.Vehicle_Make
        tickets_per_make[make] = tickets_per_make.get(make, 0) + 1
    print({k: v for k, v in sorted(
        tickets_per_make.items(), key=lambda t: t[1], reverse=True)})
