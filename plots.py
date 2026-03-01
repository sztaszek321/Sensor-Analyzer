import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

class Plots:
    def __init__(self, data):
        self.data = data

    def plot(self, data, title: str | None = None, start = None, end = None):
        y = data["value"]

        if start is None:
            start = data["time"].iloc[0]
        if end is None:
            end = data["time"].iloc[-1]
        if title is None:
            title = ""

        df = data[data["time"].between(start, end)]
        if df.empty:
            print("No data in this interval")
            return None

        x = df["time"]
        y = df["value"]

        plt.figure()

        plt.bar(x, y, color="b")
        plt.xlabel("Time")
        plt.ylabel("Value")

        plt.xticks([start, end])
        plt.title(title + " Interval in " + start + " - " + end)

        start = start.replace(" ", "_")
        start = start.replace(":", "-")
        end = end.replace(" ", "_")
        end = end.replace(":", "-")

        fig_path = "figures/" + title + " " + start + "-" + end + ".png"

        plt.savefig(fig_path)

        return fig_path

    def anomalies(self, data, anomalies, title: str | None = None, start = None, end = None):
        if start is None:
            start = data["time"].iloc[0]
        if end is None:
            end = data["time"].iloc[-1]

        interval = data[data["time"].between(start, end)]

        if interval.empty:
            print("No data in this interval")
            return None

        y = interval["value"]
        x = interval["time"]
        ya = anomalies["value"]
        xa = anomalies["time"]

        plt.figure()

        plt.bar(x, y, color="b", label="Normal")

        plt.bar(xa, ya, color="r", label="Anomaly")

        plt.xlabel("Time")
        plt.ylabel("Value")

        plt.legend()

        plt.xticks([start, end])
        plt.title(title + " Interval in " + start + " - " + end)

        start = start.replace(" ", "_")
        start = start.replace(":", "-")
        end = end.replace(" ", "_")
        end = end.replace(":", "-")

        fig_path = "figures/" + title + " " + start + "-" + end + ".png"

        plt.savefig(fig_path)

        return fig_path
