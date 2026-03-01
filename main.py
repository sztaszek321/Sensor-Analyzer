from dataValidation import *
from statsAnalyze import *
from plots import *
from buildPDF import *
from dataGenerator import *


class Main:
    def sensorAnalyzer(self) -> str:
        rpath = "Error"
        dec1 = input("Do you want to generate data? (y/n): ")
        if dec1 == "test":
            path = "data/data.csv"
            rpath = "reports/report.pdf"
        else:
            path = input("Enter data path: ")
            if dec1 == "y":
                amount = int(input("Enter amount of all samples: "))
                mu = float(input("Enter central value: "))
                sigma = float(input("Enter dispersion value: "))
                rnd = int(input("Enter round value off samples: "))
                dataGenerator(path, amount, mu, sigma, rnd) #(path: str, amount: int = 1000, mu: float = 1.0, sigma: float = 2.0, rnd: int = 2)
                print("Generating data...")
            elif dec1 == "n":
                pass
            else:
                return "Please enter y or n"


        dv = DataValidation(path)
        #check if data is ready to analyze
        if dv.checkData():
            datas = dv.getData()
            times = dv.getTime()
            values = dv.getValue()

            st = StatsAnalyze(datas)
            pl = Plots(datas)
            bl = buildPDF()

            stats = [st.mean, st.median, st.dev, st.maxi, st.mini]
            figs = []

            k = float(input("Enter value for k: "))
            anomalies = st.calcAnomaly(k)
            fp1 = pl.plot(datas, "All samples")
            fp2 = pl.anomalies(datas, anomalies, "Anomalies", None, None)
            figs = [fp1, fp2]

            fig = input("Do you want to generate figure in in a specific time range? (y/n): ")
            if fig == "y":
                print("Date format: (YEAR-MONTH-DAY HOUR:MINUTE:SECOND)")
                print("For example: 2020-01-01 00:00:10")
                while fig == "y":
                    s = input("Enter Start date: ")
                    e = input("Enter End date: ")
                    t = input("Enter Title: ")
                    fp = pl.plot(datas, t, s, e)
                    figs.append(fp)
                    fig = input("Do you want to generate more figures in an specific time range? (y/n): ")

            if dec1 != "test":
                rpath = input("Enter report path: ")

            bl.build(rpath,datas, anomalies, k, stats, figs)

        return "report is ready in: " + rpath




m = Main()
print(m.sensorAnalyzer())