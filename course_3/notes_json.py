# Serialization and Deserialization
# 
# Serializing: create persistent representation of an object
# Deserializing: reconstruct object from the serialized data 
# In general, we need a cchema to know how to use treat "special" types, i.e.,
# we must have a "contract", an agreement, between the encoding and decoding.
# General notation:
#  - load, dump -> file
#  - loads, dumps -> string

import pickle
import json
from functools import singledispatch
from datetime import datetime
from fractions import Fraction
from decimal import Decimal

# Serializing -> Encoding 

@singledispatch
def json_format(arg):
    try:
        return arg.toJSON()
    except AttributeError:
        try:
            return vars(arg)
        except TypeError:
            return str(arg)


@json_format.register(datetime)
def _(arg):
    return arg.isoformat()


@json_format.register(set)
def _(arg):
    return list(arg)


data = {}
ser_data = json.dumps(data, default=json_format)
deser_data = json.loads(ser_data)

default_encoder = json.JSONEncoder()
default_encoder.encode([1, 2, 3])


class CustomEncoder(json.JSONEncoder):
    def __init__(self, *args, **kwargs):
        super().__init__(
            skipkeys=True,
            allow_nan=False,
            indent="***",
            separators=('', ':='),

        )

    def default(self, arg):
        if isinstance(arg, datetime):
            return arg.isoformat()
        else:
            return super().default(arg)


data = {}
ser_data = json.dumps(data, cls=CustomEncoder)
deser_data = json.loads(ser_data)

# Deserializing -> Decoding 

def custom_decoder(arg):
    ret_value = arg
    if 'objecttype' in arg: 
        object_type = arg['objecttype']
        if object_type == 'datetime':
            ret_value = datetime.strptime(arg['value'], '%Y-%m-%dT%H:%M:%S')
        elif object_type == 'fraction':
            ret_value = Fraction(arg['numerator'], arg['denominator'])
    return ret_value

def custom_pairs_decoder(arg):
    return dict(arg)

def make_decimal(arg):
    return Decimal(arg)

def make_binary(arg):
    return bin(int(arg))

def make_none(_):
    return None

deser_data = json.loads(
    ser_data, 
    parse_float=make_decimal, 
    parse_int=make_binary,
    parse_constant=make_none,
    object_hook=custom_decoder,
    # object_pairs_hook=custom_pairs_decoder,
)

import re 

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

class CustomDecoder(json.JSONDecoder):
    def __init__(self, *args, **kwargs):
        super().__init__(parse_float=Decimal)

    def decode(self, arg):
        obj = super().decode(arg)
        pattern = r'"_type"\s*:\s*"point"'
        if re.search(pattern, arg):
            obj = self.make_pts(obj)
        return obj
        
    def make_pts(self, obj):
        if isinstance(obj, dict):
            if obj.get("_type", None) == 'point':
                obj = Point(obj['x'], obj['y'])
            else:
                for k, v in obj.items():
                    obj[k] = self.make_pts(v)
        elif isinstance(obj, list):
            obj = [self.make_pts(x) for x in obj]
        return obj

class CustomDecoder2(json.JSONDecoder):
    def decode(self, arg):
        pattern = r'"_type"\s*:\s*"point"'
        if re.search(pattern, arg):
            obj = json.loads(arg, object_hook=self.make_pts)
        else:
            obj = json.loads(arg)
        return obj
    
    
    def make_pts(self, obj):
        if '_type' in obj:
            return Point(obj['x'], obj['y'])
        else:
            return obj

deser_data = json.loads(ser_data, cls=CustomDecoder)

# pip install jsonschema

from jsonschema import validate
from jsonschema.exceptions import ValidationError
from json import loads, dumps, JSONDecodeError
from jsonschema import Draft4Validator

schema = {
    "type": "object",
    "properties": {
        "firstName": { "type": "string"},
        "age": {"type": "integer", "minimum": 0}
    }
}

try:
    validate(loads(data), schema)
except JSONDecodeError as ex:
    print(f"Invalid JSON: {ex}")
except ValidationError as ex:
    print(f"Validation error: {ex}")
else:
    print("JSON is valid and conforms to the schema! :)")

validator = Draft4Validator(schema)
for error in validator.iter_errors(loads(data)):
    print(error, end="\n------------------\n")

# PyYAML
import yaml
from yaml import YAMLObject, SafeLoader

data = "some valid yaml file..."
d = yaml.load(data)
print(yaml.dump(d, default_flow_style=False))

class Person(YAMLObject):
    yaml_tag = "!Person"
    yaml_loader = SafeLoader

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __repr__(self):
        return f"Person(name={self.name}, age={self.age})"

yaml.safe_load(data)

# serpy
import serpy

class Movie:
    def __init__(self, title, year, actors):
        self.title = title
        self.year = year
        self.actors = actors

class PersonSerializer(serpy.Serializer):
    name = serpy.StrField()
    age = serpy.IntField()

class MovieSerializer(serpy.Serializer):
    title = serpy.StrField()
    year = serpy.IntField()
    actors = PersonSerializer(many=True)

movie = Movie("Pepos", 2023, [Person("Pepo", 32), Person("Pepa", 27)])

ps = PersonSerializer(Person("Julian", 32))
json.dumps(MovieSerializer(movie).data)
