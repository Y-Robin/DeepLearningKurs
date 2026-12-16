# Theorieübung zu Tag 12 – GRU, LSTM und WaveNet für Wettervorhersagen

Beispiele – [Explodierende Gradienten und Gradient Clipping bei einem multivariaten RNN](../07_explodierende_gradient_clipping.ipynb), [Wie eine LSTM lernt, was sie behalten soll](../08_lstm_gates_untersuchen.ipynb), [Reset- und Update-Signal einer GRU](../09_gru_update_reset_gate.ipynb), [Kausale und dilatierte Faltungen in WaveNet](../10_kausale_dilatierte_faltungen_wavenet.ipynb)

Übungen – [Wettervorhersage mit GRU, LSTM und Fine-Tuning](02_wettervorhersage_gru_lstm_tuning.ipynb), [Rekurrente Modelle und WaveNet vergleichen](03_wettervorhersage_gru_lstm_wavenet.ipynb)

## Gradienten über die Zeit

1. Wieso kann die wiederholte Anwendung derselben Zustandsdynamik zu sehr kleinen oder großen Gradienten führen?
2. Wie wird die globale L2-Norm mehrerer Parametergradienten gebildet?
3. Was ändert Gradient Clipping an einem Update mit sehr großer Gradientennorm?
4. Wie verändert Clipping nach globaler Norm Richtung und Betrag des gesamten Gradientenvektors?
5. Warum löst Clipping das Problem verschwindender Gradienten nicht direkt?

## Gated RNNs

6. Welche Informationen führen Hidden State und Cell State in einer LSTM weiter?
7. Welche Aufgabe haben Forget Gate, Input Gate und Output Gate?
8. Welche Auswirkung hat ein Forget Gate nahe 1 auf den gespeicherten Zustand?
9. Wie unterscheidet sich die Zustandsstruktur einer GRU von der einer LSTM?
10. Wie gelangt die neue Kandidateninformation bei einer GRU zusammen mit dem alten Zustand in den nächsten Hidden State?

## Kausale Faltungen

11. Wann wäre eine Faltung entlang der Zeitachse kausal?
12. Welche Zeitabstände deckt ein Kernel der Breite 2 bei Dilatation 4 ab?
13. Wie groß ist das Receptive Field bei drei kausalen Faltungsschichten mit Kernelbreite 2 und Dilatationen 1, 2 und 4 bei Schrittweite 1?
14. Was bedeutet ein Receptive Field von 8 für ein Eingabefenster mit 24 Zeitschritten?
15. Warum bewahrt linksseitiges Padding mit Nullen bei einer Faltung die Kausalität?

## Rekurrenz und kausale Faltungen

16. Worin unterscheiden sich GRU und WaveNet bei der Parallelisierbarkeit über Zeitschritte während des Trainings?
17. Welche Aufgabe erfüllt die Dilatation zusätzlich zur Wahl der Kernelbreite?
18. Was begrenzt den maximalen historischen Kontext bei einem kausalen Faltungsnetz mit fester Architektur?
19. Warum eröffnet der additive Pfad des LSTM-Cell-States einen günstigeren Weg für Gradienten über viele Zeitschritte?
20. Warum haben Faltungen mit Kernelbreite 3 und verschiedenen Dilatationen bei gleichen Kanalzahlen dieselbe Parameterzahl?
