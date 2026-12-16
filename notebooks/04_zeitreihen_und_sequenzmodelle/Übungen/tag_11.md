# Theorieübung zu Tag 11 – Zeitreihen, AR/ARMA und erste RNNs

Beispiele – [Eine Zeitreihe in Trainingssequenzen umwandeln](../01_zeitreihe_trainingssequenzen.ipynb), [Einfache AR-Vorhersage als Ausgangspunkt](../02_ar_vorhersage.ipynb), [AR und ARMA trainieren und vergleichen](../03_ar_zu_arma.ipynb), [Mit einem RNN den nächsten Zeitreihenwert vorhersagen](../04_rnn_hidden_state.ipynb), [Sequence-to-Vector und Sequence-to-Sequence](../05_rnn_ein_und_ausgabeformen.ipynb), [Einfaches und gestapeltes RNN vergleichen](../06_einfaches_und_gestapeltes_rnn.ipynb)

Übungen – [Ein- und Ausgabeformen einfacher RNNs](01_rnn_ein_und_ausgabeformen.ipynb)

## Aus Zeitreihen Trainingsbeispiele bauen

1. Welche historischen Werte verwenden Sie bei Fensterlänge 4, um den nächsten Wert nach Zeitpunkt 10 vorherzusagen?
2. Was ist der Unterschied zwischen Fensterlänge und Vorhersagehorizont?
3. Warum ordnen Sie Training und Test zeitlich statt mit einer zufälligen Zeilenauswahl?
4. Wie skalieren Sie die Raumklimadaten, ohne Statistiken aus der Zukunft zu übernehmen?
5. Welche triviale Vorhersage können Sie als Persistenz-Baseline für eine Temperaturreihe verwenden?

## AR und ARMA

6. Welche vergangenen Werte nutzt ein AR(2)-Modell für die Vorhersage?
7. Welcher zusätzliche Term steckt im MA-Teil eines ARMA-Modells?
8. Wie unterscheiden sich ein gleitender Mittelwert zur Glättung und ein MA-Term im ARMA-Modell?
9. Was bedeutet Autokorrelation in den Fehlern eines Zeitreihenmodells?
10. Wie ändern sich die verfügbaren Eingaben, wenn Sie vom Ein-Schritt-Forecast zur rekursiven Mehr-Schritt-Prognose wechseln?

## RNN verstehen

11. Welche beiden Eingaben gehen in die Berechnung des nächsten Hidden State ein?
12. Wie viele zeitliche Ausgaben hat ein RNN mit `return_sequences=True` bei 24 Eingabezeitschritten?
13. Welche Bedeutung haben die drei Achsen eines TensorFlow-RNN-Eingabebatches?
14. Wann würden Sie nur den letzten Hidden State an einen Vorhersagekopf weitergeben?
15. Welche Shape braucht die erste Schicht eines gestapelten RNN am Ausgang, damit die nächste Schicht wieder eine Sequenz erhält?

## Vorhersagehorizonte und Sequenzausgaben

16. Was unterscheidet eine direkte Sechs-Stunden-Vorhersage von sechs rekursiven Ein-Stunden-Vorhersagen?
17. Welche Zielzeitpunkte gehören zu einem Eingabefenster bis Zeitpunkt t, wenn das Modell die nächsten drei Zeitpunkte gemeinsam vorhersagt?
18. Was unterscheidet die fest gewählten Lags eines AR-Modells vom rekurrenten Zustand eines RNN?
19. Wie entsteht Fehlerfortpflanzung bei einer rekursiven Mehr-Schritt-Prognose?
20. Welche Informationen kann ein RNN mit mehreren Eingabemerkmalen nutzen, die ein univariates AR-Modell nicht erhält?
