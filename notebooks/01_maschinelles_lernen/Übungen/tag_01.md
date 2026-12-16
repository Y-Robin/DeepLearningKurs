# Theorieübung zu Tag 01 – Datenanalyse und Regression

Beispiele – [Daten, Samples, Ausreißer und Korrelation](../01_daten_samples_ausreisser_korrelation.ipynb), [Regression mit Mietpreisen](../02_regression_mietpreise.ipynb)

Übungen – [Überwachtes Lernen - Regression mit linearen Modellen](01_regression_supervised.ipynb)

## Daten verstehen

1. Welche Einheit hat eine Beobachtung in der Mietpreisaufgabe?
2. Welche Spalten kommen als Eingaben infrage und welche Spalte ist das Ziel?
3. Was unterscheidet ein diskretes von einem kontinuierlichen Merkmal?
4. Welche Stichprobenverzerrung wäre zu erwarten, wenn die Daten nur aus einem Stadtteil kommen?
5. Warum kann ein einzelner extremer Datenpunkt den Pearson-Korrelationskoeffizienten stark verändern?

## Daten untersuchen

6. Wie unterscheiden sich Mittelwert und Median einer Stichprobe mit wenigen sehr hohen Mieten?
7. Was unterscheidet einen seltenen, gültigen Wert von einem Messfehler?
8. Warum kann eine starke Korrelation zwischen Wohnfläche und Miete je nach Stadtteil unterschiedlich ausfallen?
9. Worin unterscheiden sich Randverteilung und gemeinsame Verteilung zweier Merkmale?
10. Welche Information geht verloren, wenn Sie nur die Korrelationsmatrix betrachten?

## Einfache Regression

11. Welche Vorhersage liefert ein konstantes Modell, das den mittleren Trainingsmietpreis ausgibt?
12. Wie interpretieren Sie eine Steigung von 8 Euro pro Quadratmeter?
13. Wie berechnen Sie das Residuum bei 900 Euro tatsächlicher und 840 Euro vorhergesagter Miete, wenn es als Ist minus Prognose definiert ist?
14. Welchen Einfluss haben große Fehler auf den MSE im Vergleich zum MAE?
15. Was bedeutet Heteroskedastizität bei den Fehlern eines Regressionsmodells?

## Lineare Modelle und Generalisierung

16. Was unterscheidet eine einfache von einer multiplen linearen Regression?
17. Warum kann ein zusätzliches Merkmal den Trainingsfehler senken und gleichzeitig die Generalisierung verschlechtern?
18. Was ist der Unterschied zwischen Interpolation und Extrapolation?
19. Warum hat der MAE bei der Mietpreisregression die Einheit Euro und der MSE die Einheit Euro zum Quadrat?
20. Welche Rolle spielt ein Interaktionsterm, wenn der Einfluss der Wohnfläche vom Stadtteil abhängt?
