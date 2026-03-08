from datetime import datetime, timezone, timedelta
from collections import namedtuple

Transaction = namedtuple("Transaction", "transaction_code account_number time_utc transaction_id time")


class TimeZone:
    def _init__(self, delta_hours, delta_minutes, name):
        self._tzone = timezone(timedelta(hours=delta_hours, minutes=delta_minutes), name)


class Account:
    MIR = None
    LAST_TRANSACTION_NUMBER = 0

    def __init__(self, account_number, first_name, last_name, tzone=timezone.utc, balance=0):
        self._account_number = account_number
        self.first_name = first_name
        self.last_name = last_name
        self._full_name = None
        self._tzone = tzone
        self._balance = balance
        Account.das


    @property
    def account_number(self):
        return self._account_number


    @property
    def first_name(self):
        return self._first_name


    @first_name.setter
    def first_name(self, first_name):
        self._first_name = first_name
        self._full_name = None


    @property
    def last_name(self):
        return self._last_name


    @last_name.setter
    def last_name(self, last_name):
        self._last_name = last_name
        self._full_name = None


    @property
    def full_name(self):
        if self._full_name is None:
            self._full_name = f'{self.first_name} {self.last_name}'
        return self._full_name


    @property
    def balance(self):
        return self._balance


    @classmethod
    def update_transaction_number(cls):
        cls.LAST_TRANSACTION_NUMBER += 1


    @classmethod
    def get_MIR(cls):
        if cls.MIR is None:
            raise Exception("MIR is not yet set")
        return cls.MIR


    @classmethod
    def set_MIR(cls, mir):
        if mir < 0 or mir > 1:
            raise Exception("MIR should be in range [0, 1]")
        cls.MIR = mir


    def _withdraw(self, amount):
        if amount > self.balance:
            raise Exception("Cannot withdraw more than in account")
        self._balance -= amount


    def withdraw(self, amount):
        try:
            self._withdraw(amount)
        except:
            return self.create_confirmation_code("X")
        return self.create_confirmation_code("W")


    def _deposit(self, amount):
        self._balance += amount


    def deposit(self, amount):
        self._deposit(amount)
        return self.create_confirmation_code("D")


    def deposit_interest(self):
        amount = self.get_MIR() * self.balance
        self._deposit(amount)
        return self.create_confirmation_code("I")


    def create_confirmation_code(self, transaction_code):
        self.update_transaction_number()
        timestamp = datetime.now(timezone.utc).strftime("%Y%m%d%H%M%S")
        return f'{transaction_code}-{self.account_number}-{timestamp}-{self.LAST_TRANSACTION_NUMBER}'


    @staticmethod
    def parse_confirmation_code(confirmation_code, tzone):
        confirmation_code_fields = confirmation_code.split("-")
        utc_transaction_time = datetime.strptime(confirmation_code_fields[-2], "%Y%m%d%H%M%S")
        confirmation_code_fields[-2] = utc_transaction_time.strftime("%Y-%m-%dT%H:%M:%S")
        transaction_time = utc_transaction_time.astimezone(tzone)
        confirmation_code_fields.append(transaction_time.strftime('%Y-%m-%d %H:%M:%S') + f" ({transaction_time.tzname()})")
        return Transaction(*confirmation_code_fields)
        

