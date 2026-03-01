## SENSOR ANALYZER

#### ENG:
The Sensor Analyzer project aims to develop a simple tool for analyzing measurement data from a single process sensor. The program reads data stored in a CSV file, where each sample consists of a timestamp and a measured value. Based on the loaded data, the application performs a statistical analysis of the signal, including the calculation of the mean, median, standard deviation, minimum value, and maximum value.

The next stage of the program involves anomaly detection. An anomaly is defined as a sample whose value deviates from the mean by more than a specified multiple of the standard deviation. This parameter should be configurable, allowing comparison of results for different sensitivity levels of the detection algorithm.

The program generates a plot of the signal over time, with detected anomalies clearly highlighted in a distinct manner compared to normal samples. The plot is saved as an image file and is not displayed on the screen during execution.

The final output of the program is a text-based report summarizing the analysis, including the calculated statistics, the number of detected anomalies, and the percentage of samples classified as anomalous. The project is educational in nature and serves as an introduction to working with data in Python, preparing the foundation for further exploration of libraries such as Pandas, Numpy, Matplotlib and machine learning methods.

#### PL:
Projekt „Sensor Analyzer” ma na celu stworzenie prostego narzędzia do analizy danych pomiarowych z jednego czujnika procesowego. Program wczytuje dane zapisane w pliku CSV, gdzie każda próbka składa się ze znacznika czasu oraz wartości pomiaru. Na podstawie wczytanych danych wykonywana jest analiza statystyczna sygnału obejmująca obliczenie średniej, mediany, odchylenia standardowego, wartości minimalnej oraz maksymalnej.

Następnym krokiem działania programu jest wykrycie anomalii w sygnale. Anomalia definiowana jest jako próbka, której wartość różni się od średniej o więcej niż zadany wielokrotność odchylenia standardowego. Wartość tego parametru powinna być możliwa do zmiany, aby umożliwić porównanie wyników dla różnych ustawień czułości detekcji.

Program generuje wykres przedstawiający przebieg sygnału w czasie, na którym anomalie są wyraźnie oznaczone w odmienny sposób niż pozostałe próbki. Wykres zapisywany jest do pliku graficznego i nie jest wyświetlany na ekranie podczas działania programu.

Ostatecznym wynikiem działania programu jest raport tekstowy zawierający podsumowanie analizy, w tym obliczone statystyki, liczbę wykrytych anomalii oraz procent próbek uznanych za anomalne. Projekt ma charakter edukacyjny i stanowi wprowadzenie do dalszej pracy z danymi, biblioteką Pandas, Numpy, Matplotlib oraz metodami uczenia maszynowego.