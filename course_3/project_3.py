import json
from functools import singledispatch
from datetime import date, datetime
from decimal import Decimal
import re
from pprint import pprint


class Stock:
    def __init__(self, symbol, date, open_, high, low, close, volume):
        self.symbol = symbol
        self.date = date
        self.open = open_
        self.high = high
        self.low = low
        self.close = close
        self.volume = volume

    def __repr__(self):
        return f"Stock(symbol={self.symbol}, date={self.date}, open_={self.open}, high={self.high}, low={self.low}, close={self.close}, volume={self.volume}"


class Trade:
    def __init__(self, symbol, timestamp, order, price, volume, commission):
        self.symbol = symbol
        self.timestamp = timestamp
        self.order = order
        self.price = price
        self.commission = commission
        self.volume = volume

    def __repr__(self):
        return f"Trade(symbol={self.symbol}, timestamp={self.timestamp}, order={self.order}, price={self.price}, volume={self.volume}, commission={self.commission}"

# class CustomEncoder(json.JSONEncoder):
#     def __init__(self, *args, **kwargs):
#         super().__init__(indent= 2)

#     def default(self, arg):
#         if isinstance(arg, Stock) or isinstance(arg, Trade):
#             obj = vars(arg)
#             obj["objecttype"] = arg.__class__.__name__
#             return obj
#         elif isinstance(arg, datetime):
#             return {
#                 'objecttype': 'datetime',
#                 'value': arg.isoformat()
#             }
#         elif isinstance(arg, date):
#              return {
#                 'objecttype': 'date',
#                 'value': arg.isoformat()
#             }
#         elif isinstance(arg, Decimal):
#             return {
#                 'objecttype': 'decimal',
#                 'value': str(arg)
#             }
#         else:
#             super().default(arg)


class CustomEncoder(json.JSONEncoder):
    def __init__(self, *args, **kwargs):
        super().__init__(indent=2)

    def default(self, arg):
        if isinstance(arg, Stock) or isinstance(arg, Trade):
            obj = vars(arg)
            obj["objecttype"] = arg.__class__.__name__
            return obj
        elif isinstance(arg, datetime) or isinstance(arg, date):
            return arg.isoformat()
        elif isinstance(arg, Decimal):
            return str(arg)
        else:
            super().default(arg)


# class CustomDecoder(json.JSONDecoder):
#     def decode(self, arg):
#         pattern = r'"object"'
#         if re.search(pattern, arg):
#             obj = json.loads(arg, object_hook=self.convert_item)
#         else:
#             obj = json.loads(arg)
#         return obj


#     def convert_item(self, obj):
#         ret_value = obj
#         if 'objecttype' in obj:
#             object_type = obj['objecttype']
#             if object_type == "Stock":
#                 del obj['objecttype']
#                 obj["open_"] = obj.pop("open")
#                 ret_value = Stock(**obj)
#             elif object_type == "Trade":
#                 del obj['objecttype']
#                 ret_value = Trade(**obj)
#             if object_type == 'datetime':
#                 ret_value = datetime.strptime(obj['value'], '%Y-%m-%dT%H:%M:%S')
#             elif object_type == 'date':
#                 ret_value = datetime.strptime(obj['value'], '%Y-%m-%d').date()
#             elif object_type == "decimal":
#                 ret_value = Decimal(obj['value'])
#         return ret_value

def decode_stock(d):
    s = Stock(
        d['symbol'],
        date.fromisoformat(d['date']),
        Decimal(d['open']),
        Decimal(d['high']),
        Decimal(d['low']),
        Decimal(d['close']),
        int(d['volume'])
    )

    return s


def decode_trade(d):
    s = Trade(
        d['symbol'],
        datetime.fromisoformat(d['timestamp']),
        d['order'],
        Decimal(d['price']),
        int(d['volume']),
        Decimal(d['commission'])
    )

    return s

class CustomDecoder(json.JSONDecoder):
    def decode(self, arg):
        pattern = r'"objecttype"'
        if re.search(pattern, arg):
            obj = json.loads(arg, object_hook=self.parse_financials)
        else:
            obj = json.loads(arg)
        return obj
 
    def parse_financials(self, d):    
        object_type = d.get('objecttype', None)
        if object_type == 'Stock':
            return decode_stock(d)
        elif object_type == 'Trade':
            return decode_trade(d)
        return d


activity = {
    "quotes": [
        Stock('TSLA', date(2018, 11, 22),
              Decimal('338.19'), Decimal('338.64'), Decimal('337.60'), Decimal('338.19'), 365_607),
        Stock('AAPL', date(2018, 11, 22),
              Decimal('176.66'), Decimal('177.25'), Decimal('176.64'), Decimal('176.78'), 3_699_184),
        Stock('MSFT', date(2018, 11, 22),
              Decimal('103.25'), Decimal('103.48'), Decimal('103.07'), Decimal('103.11'), 4_493_689)
    ],

    "trades": [
        Trade('TSLA', datetime(2018, 11, 22, 10, 5, 12),
              'buy', Decimal('338.25'), 100, Decimal('9.99')),
        Trade('AAPL', datetime(2018, 11, 22, 10, 30, 5),
              'sell', Decimal('177.01'), 20, Decimal('9.99'))
    ]
}

ser_data = json.dumps(activity, cls=CustomEncoder)
print(f"{25 * '*'} Serialized {25 * '*'}")
print(ser_data)

deser_data = json.loads(ser_data, cls=CustomDecoder)
print(f"{25 * '*'} Deserialized {25 * '*'}")
pprint(deser_data)
