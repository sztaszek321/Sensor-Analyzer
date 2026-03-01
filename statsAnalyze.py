import numpy as np

class StatsAnalyze:
    def __init__(self, data):
        self.data = data
        self.time = self.data["time"]
        self.value = self.data["value"]
        self.mean = np.mean(self.value)
        self.median = np.median(self.value)
        self.dev = np.std(self.value)
        self.mini = np.min(self.value)
        self.maxi = np.max(self.value)

    def calcAnomaly(self, p: float):
        anomaly = self.data[~self.data["value"].between(self.mean - p * self.dev, self.mean + p * self.dev)]
        return anomaly

