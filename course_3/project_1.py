from functools import reduce

composers = {'Johann': 65, 'Ludwig': 56, 'Frederic': 39, 'Wolfgang': 35}


def sorted_by_value(some_dict, *, reverse=False):
    return dict(sorted(some_dict.items(), key=lambda x: x[1], reverse=reverse))


def get_intersection(d1, d2, *dict_args):
    common_keys = reduce(lambda acc, d: acc & d.keys(),
                         dict_args, d1.keys() & d2.keys())
    return {k: tuple([d1[k], d2[k]] + [d[k] for d in dict_args]) for k in common_keys}


def get_merged_count(*dict_args):
    merged_count = dict()
    for current_dict in dict_args:
        for k, v in current_dict.items():
            merged_count[k] = merged_count.get(k, 0) + v
    return sorted_by_value(merged_count, reverse=True)


def get_unbalanced_resources(*dict_args):
    all_keys = reduce(lambda acc, d: acc | d.keys(), dict_args)
    unbalanced_resources = set()
    for k in all_keys:
        if not all(map(lambda x: x.get(k), dict_args)):
            unbalanced_resources.add(k)
    return {resource: tuple(d.get(resource, 0) for d in dict_args) for resource in unbalanced_resources}


def get_unbalanced_resources(d1, d2, *dict_args):
    all_keys = reduce(
        lambda acc, d: acc | d.keys(),
        dict_args, d1.keys() | d2.keys()
    )

    common_keys = reduce(
        lambda acc, d: acc & d.keys(),
        dict_args, d1.keys() & d2.keys()
    )

    all_dicts = (d1, d2, *dict_args)
    unbalanced_resources = all_keys - common_keys

    return {resource: tuple(d.get(resource, 0) for d in all_dicts) for resource in unbalanced_resources}


if __name__ == "__main__":
    print(sorted_by_value(composers))

    d1 = {"a": 1, "b": 2, "c": 3, "d": 4}
    d2 = {"b": 20, "c": 30, "y": 40, "z": 50}
    print(get_intersection(d1, d1))
    print(get_intersection(d1, d2))
    print(get_intersection(d1, d2, d1, d2))

    d1 = {'python': 10, 'java': 3, 'c#': 8, 'javascript': 15}
    d2 = {'java': 10, 'c++': 10, 'c#': 4, 'go': 9, 'python': 6}
    d3 = {'erlang': 5, 'haskell': 2, 'python': 1, 'pascal': 1}
    print(get_merged_count(d1, d2, d3))

    n1 = {'employees': 100, 'employee': 5000, 'users': 10, 'user': 100}
    n2 = {'employees': 250, 'users': 23, 'user': 230}
    n3 = {'employees': 150, 'users': 4, 'login': 1000}
    print(get_unbalanced_resources(n1, n2, n3))
