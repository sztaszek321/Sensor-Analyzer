import os

from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import *

class buildPDF:
    def build(self, path: str, data, anomalies, k: float, stats: list, figs: list[str] = None):
        doc = SimpleDocTemplate(path, leftMargin=2*cm,rightMargin=2*cm,topMargin=2*cm,bottomMargin=2*cm)
        sample_style_sheet = getSampleStyleSheet()
        flowables = []

        # --- heading ---
        p = Paragraph("Sensor Analyzer Report", sample_style_sheet['Heading1'])
        flowables.append(p)
        p = Paragraph("time interval: " + data["time"].iloc[0] + " - " + data["time"].iloc[-1], sample_style_sheet['Heading2'])
        flowables.append(p)

        ### --- stats ---
        p = Paragraph("Stats:", sample_style_sheet['Heading3'])
        flowables.append(p)
        p = Paragraph("Mean: " + f"{stats[0]:.2f}", sample_style_sheet['BodyText'])
        flowables.append(p)
        p = Paragraph("Median: " + f"{stats[1]:.2f}", sample_style_sheet['BodyText'])
        flowables.append(p)
        p = Paragraph("Standard deviation: " + f"{stats[2]:.2f}", sample_style_sheet['BodyText'])
        flowables.append(p)
        p = Paragraph("Maximum value: " + str(stats[3]), sample_style_sheet['BodyText'])
        flowables.append(p)
        p = Paragraph("Minimum value: " + str(stats[4]), sample_style_sheet['BodyText'])
        flowables.append(p)
        p = Paragraph("An anomaly is defined as a value outside the interval (mean ± k·std), where k = " + str(k), sample_style_sheet['Heading5'])
        flowables.append(p)

        dataSize = data["time"].size
        anomaliesSize = anomalies["time"].size

        p = Paragraph("Number of all samples: " + str(dataSize), sample_style_sheet['BodyText'])
        flowables.append(p)
        p = Paragraph("Detected anomalies: " + str(anomaliesSize), sample_style_sheet['BodyText'])
        flowables.append(p)
        p = Paragraph("Percentage of anomalies: " + f"{(100 * anomaliesSize/dataSize):.2f}" + "%", sample_style_sheet['BodyText'])
        flowables.append(p)

        # --- anomalies ---
        if anomalies is not None:
            a = int("How much anomalies do you want to print?")
            if a != 0:
                c = 0
                table_rows = []
                table_rows.append(["Time", "Value"])
                flowables.append(Paragraph("Anomalies table:", sample_style_sheet['Heading3']))
                for row in anomalies.itertuples(index=False):
                    c += 1
                    table_rows.append([row.time, str(row.value)])
                    if c == a or c == anomaliesSize:
                        continue
                flowables.append(Table(table_rows))

        # --- figures ---
        f = input("Do you want to print any figure? (y/n)")
        if f == "y":
            if figs is not None:
                flowables.append(Paragraph("Figures", sample_style_sheet['Heading3']))
                for fig in figs:
                    if input("Do you want to plot (y/n): " + os.path.basename(fig)) == "y":
                        flowables.append(Paragraph(os.path.basename(fig), sample_style_sheet['Heading5']))
                        flowables.append(Image(fig, width=12*cm, height=9*cm))

        # --- summary ---
        #p = Paragraph("Summary",sample_style_sheet['Heading2'])
        #flowables.append(p)
        doc.build(flowables)