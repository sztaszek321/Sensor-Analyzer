import datetime
import random
import pandas as pd

def dataGenerator(path: str, amount: int = 1000, mu: float = 1.0, sigma: float = 2.0, rnd: int = 2):
    time_data = [datetime.datetime(2020, 1, 1, 0, 0, 0)] * amount
    value_data = [0.0] * amount

    time_data[0] = datetime.datetime(2020, 1, 1, 0, 0, 0)
    value_data[0] = round(mu, rnd)

    for i in range(1, amount):
        time_data[i] = time_data[i-1] + datetime.timedelta(0, 1)
        value_data[i] = round(random.gauss(mu, sigma), rnd)

    df = pd.DataFrame({
        "time": time_data,
        "value": value_data
    })

    df.to_csv(path, sep=";", index=False)
