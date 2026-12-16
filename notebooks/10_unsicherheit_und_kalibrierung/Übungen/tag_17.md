# Theorieübung zu Tag 17 – Unsicherheit, Kalibrierung und MC-Dropout

Beispiele – [Bayessches neuronales Netz: Belastung und Verformung](../01_bayessches_neuronales_netz_regression.ipynb), [Klassifikation: kalibrierte Konfidenz und MC-Dropout](../02_klassifikation_kalibrierung_mc_dropout.ipynb)

Übungen – [Unsicherheitsworkflow auf Weinlabor-Daten übertragen](01_unsicherheitsmodell_transfer.ipynb)

## Arten von Unsicherheit

1. Welche Bedeutung haben aleatorische und epistemische Unsicherheit bei einer Vorhersage?
2. Welcher Anteil der Unsicherheit könnte in den Weinlabor-Daten durch Messrauschen entstehen?
3. Wie erwarten Sie, dass sich epistemische Unsicherheit außerhalb des Trainingsbereichs einer Regression verhält?
4. Welche Art von Unsicherheit lässt sich durch zusätzliche repräsentative Trainingsbeispiele eher reduzieren?
5. Was unterscheidet ein Vorhersageintervall für eine neue Beobachtung von einem Intervall für den geschätzten Mittelwert?

## Bayessche Netze und MC-Dropout

6. Welche Rolle spielt der Prior bei einem bayesschen Netz?
7. Was verändert sich zwischen mehreren Vorhersagen für dieselbe Eingabe mit aktivem MC-Dropout?
8. Wie schätzen Sie aus vielen stochastischen Vorhersagen Mittelwert und Streuung?
9. Welche Unsicherheitskomponente nähern stochastische Forward Passes mit MC-Dropout an?
10. Was passiert mit dem Monte-Carlo-Schätzfehler des Mittelwerts, wenn mehr unabhängige Forward Passes verwendet werden?

## Kalibrierung

11. Was bedeutet es, wenn ein Modell bei Vorhersagen mit etwa 80 Prozent Konfidenz in ungefähr 80 Prozent der Fälle richtig liegt?
12. Was bedeutet Überkonfidenz im Verhältnis von vorhergesagter Konfidenz und empirischer Trefferhäufigkeit?
13. Was fasst der Expected Calibration Error über die Bins zusammen?
14. Warum sollte ein Kalibrierungsparameter auf von den ursprünglichen Trainingsdaten getrennten Daten angepasst werden?
15. Warum ändert eine gemeinsame positive Temperatur bei der Skalierung der Logits typischerweise die Konfidenz, während die Rangfolge der Klassen gleich bleibt?

## Unsicherheit bei tabellarischen Daten

16. Warum kann ein kleines Trainingsset zu größerer epistemischer Unsicherheit führen?
17. Warum zählen aus Testdaten berechnete Skalierungsparameter auch ohne Verwendung der Testlabels als Leakage?
18. Warum können zwei Modelle dieselbe Accuracy und unterschiedliche Kalibrierung haben?
19. Wie funktioniert eine Enthaltungsregel mit einem Konfidenzschwellenwert?
20. Was bedeutet Abdeckung, wenn ein Klassifikator bei geringer Sicherheit keine Vorhersage abgibt?
