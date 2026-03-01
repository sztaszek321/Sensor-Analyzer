import pandas as pd
import os
from pandas.core.dtypes.common import is_numeric_dtype, is_datetime64_dtype


class DataValidation:
    def __init__(self, path: str):
        self.data = pd.read_csv(path, sep=";")
        self.time = pd.to_datetime(self.data["time"])
        self.value = self.data["value"]

    def getData(self):
        return self.data

    def getTime(self):
        return self.time

    def getValue(self):
        return self.value

    def checkData(self) -> bool:
        errors = []
        if not is_datetime64_dtype(self.time):
            errors.append("wrong datatype for time (np.datetime64)")
        if not is_numeric_dtype(self.value):
            errors.append("wrong value for value, must be numeric")
        if len(self.value) != len(self.time):
            errors.append("time and value have different length")

        if errors:
            for e in errors:
                print(e)
            return False

        print("data is okay, ready to analyze")
        return True