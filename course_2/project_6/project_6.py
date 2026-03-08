import csv
from contextlib import contextmanager

fname = "cars.csv"
converters = (str, float, int, float, float, float, float, float, str)


def coroutine(gen_func):
    def inner(*args, **kwargs):
        gen = gen_func(*args, **kwargs)
        next(gen)
        return gen
    return inner


def read_data_pull(fname):
    with open(fname) as f:
        dialect = csv.Sniffer().sniff(f.read(2000))
        f.seek(0)
        reader = csv.reader(f, dialect=dialect)
        next(reader)
        yield from reader


@coroutine
def convert_data(next_gen):
    while True:
        row = yield
        parsed_row = [converter(field)
                      for field, converter in zip(row, converters)]
        next_gen.send(parsed_row)


@coroutine
def filter_data(filter_predicate, next_gen):
    while True:
        row = yield
        if filter_predicate(row):
            next_gen.send(row)


@coroutine
def print_data():
    while True:
        row = yield
        print(row)


@coroutine
def pipeline_coroutine(name_filters):
    target = print_data()

    for name in name_filters:
        target = filter_data(lambda row, x=name: x in row[0], target)

    target = convert_data(target)

    while True:
        received = yield
        target.send(received)


@contextmanager
def pipeline(name_filters):
    p = pipeline_coroutine(name_filters)
    try:
        yield p
    finally:
        p.close()


with pipeline(('Chevrolet', 'Landau', 'Carlo')) as p:
    for row in read_data_pull(fname):
        p.send(row)
