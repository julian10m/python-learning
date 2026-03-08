from collections import defaultdict, Counter
from itertools import repeat, chain
from functools import reduce

def sorted_by_value(some_dict, *, reverse=False):
    return dict(sorted(some_dict.items(), key=lambda x: x[1], reverse=reverse))

def get_merged_count_defaultdict(*dict_args):
    merged_count = defaultdict(int)
    for current_dict in dict_args:
        for k, v in current_dict.items():
            merged_count[k] += v
    return sorted_by_value(merged_count, reverse=True)

def get_merged_count_counter0(*dict_args):
    def merge(acc, d):
        acc.update(d)
        return acc
    cnt = reduce(merge, dict_args, Counter())
    return dict(cnt.most_common())

def get_merged_count_counter(*dict_args):
    cnt = reduce(lambda acc, d: acc + Counter(d), dict_args, Counter())
    return dict(cnt.most_common())
    

def get_merged_count_counter2(*dict_args):
    return dict(Counter(chain.from_iterable(repeat(*item) for d in dict_args for item in d.items())).most_common())

d1 = {'python': 10, 'java': 3, 'c#': 8, 'javascript': 15}
d2 = {'java': 10, 'c++': 10, 'c#': 4, 'go': 9, 'python': 6}
d3 = {'erlang': 5, 'haskell': 2, 'python': 1, 'pascal': 1}
print(get_merged_count_defaultdict(d1, d2, d3))
print(get_merged_count_counter0(d1, d2, d3))
print(get_merged_count_counter(d1, d2, d3))
print(get_merged_count_counter2(d1, d2, d3))


from random import seed, choices

eye_colors = ("amber", "blue", "brown", "gray", "green", "hazel", "red", "violet")

class Person:
    def __init__(self, eye_color):
        self.eye_color = eye_color

seed(0)

def get_dist(persons):
    colors_dist = Counter({k: 0 for k in eye_colors})
    colors_dist.update(p.eye_color for p in persons)
    return colors_dist

persons = [Person(color) for color in choices(eye_colors[2:], k = 50)]
print(get_dist(persons).most_common())

import json
from collections import ChainMap

def read_json(fname):
    with open(fname) as f:
        data = json.load(f)
    return data

def chain_dicts(d1, d2):
    keys_common_dicts = (k for k in d1.keys() & d2.keys() if isinstance(d1[k],dict))
    
    prioritize = {}
    for k in keys_common_dicts:
        prioritize[k] = chain_dicts(d1[k], d2[k])

    return ChainMap(prioritize, d1, d2) if prioritize else ChainMap(d1, d2)
    

def setup(env_name):
    if env_name not in ["dev", "prod"]:
        raise ValueError("The available envs are dev and prod")

    common_dict = read_json("common.json")
    env_dict = read_json(f"{env_name}.json")
    
    return chain_dicts(env_dict, common_dict)

from pprint import pprint

chained = setup("dev")
pprint(chained)
# print(chained["database"]["db_name"])

# pprint(setup("prod"))

pprint(
    chain_dicts(
        {"a": { "c": 100 }, "b": { "bb": 10, }}, 
        {"b": { "bb": 100}}
    )
)

d1 = {1: 10}
d2 = {1: 200, 2: 20}
bbb = ChainMap(d1, d2)
bbb[1] = 23
print(bbb)
print(d1)