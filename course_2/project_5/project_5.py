import csv
from collections import namedtuple
import itertools
from contextlib import contextmanager

filenames = ("cars.csv", "personal_info.csv")
class_names = ("Car", "PersonalInfo")


@contextmanager
def get_iter(fname):
    file = open(fname)
    try:
        dialect = csv.Sniffer().sniff(file.read(2000))
        file.seek(0)
        read_data = csv.reader(file, dialect=dialect)
        header = map(lambda x: x.lower(), next(read_data))
        nt_class = namedtuple("Data", header)
        yield (nt_class(*row) for row in read_data)
    finally:
        file.close()


class FileParser:
    def __init__(self, fname):
        self.fname = fname

    def __enter__(self):
        return iter(self)

    def __iter__(self):
        self._f = open(self.fname)
        self.read_data = csv.reader(self._f, dialect=self.get_dialect())
        header = map(lambda x: x.lower(), next(self.read_data))
        self._nt_class = namedtuple("Data", header)
        return self

    def get_dialect(self):
        sample = self._f.read(2000)
        self._f.seek(0)
        return csv.Sniffer().sniff(sample)

    def __next__(self):
        if self._f.closed:
            raise StopIteration
        else:
            return self._nt_class(*next(self.read_data))

    def __exit__(self, exc_type, exc_value, exc_tb):
        self._f.close()
        return False


for fname in filenames:
    with FileParser(fname) as data:
        for row in itertools.islice(data, 5):
            print(row)

for fname in filenames:
    with get_iter(fname) as iter:
        for row in itertools.islice(iter, 5):
            print(row)
