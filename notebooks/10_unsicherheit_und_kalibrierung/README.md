# Unsicherheit und Kalibrierung

Dieses Set ergänzt Punktvorhersagen um eine Aussage darüber, wie verlässlich eine
Vorhersage ist. Die Beispiele verwenden PyTorch und scikit-learn und laufen
ohne zusätzliche Abhängigkeiten aus dem Kurs-Setup.

| Datei | Inhalt |
| --- | --- |
| [01_bayessches_neuronales_netz_regression.ipynb](01_bayessches_neuronales_netz_regression.ipynb) | Bauteilbelastung von 1 bis 10 kN und Verformung als Regression. Die Messpräzision und NLL sind überall gleich; zwischen 6 und 7 kN existieren nur wenige, aber vorhandene Versuche. Alle 40 Regressionsgewichte sind Verteilungen. Das lokal breite Band entsteht ausschließlich aus 250 neu gezogenen Gewichtsvektoren. |
| [02_klassifikation_kalibrierung_mc_dropout.ipynb](02_klassifikation_kalibrierung_mc_dropout.ipynb) | Klassifiziert handschriftliche Ziffern, kalibriert die Softmax-Konfidenz mit Temperature Scaling und leitet unsichere Fälle an eine menschliche Prüfung weiter. |
| [01_unsicherheitsmodell_transfer.ipynb](%C3%9Cbungen/01_unsicherheitsmodell_transfer.ipynb) | Überträgt wahlweise den Regressions- oder Klassifikationsworkflow auf einen neuen realen scikit-learn-Datensatz. |

## Didaktische Reihenfolge

1. Im Regressionsbeispiel wird die Herleitung aus den Folien direkt umgesetzt:
   `qφ(W)` approximiert den Gewichts-Posterior, der negative ELBO trainiert
   `mu` und `rho`, und wiederholte Gewichtsziehungen erzeugen die
   Posterior-Predictive-Verteilung.
2. Das Klassifikationsbeispiel zeigt, warum ein hoher Softmax-Wert noch keine
   verlässliche Wahrscheinlichkeit ist.
3. In der Übung werden nicht nur Modellschichten kopiert. Die Teilnehmenden
   übertragen Datensplit, Skalierung, Loss, Unsicherheitsmaß, Kalibrierung und
   eine konkrete Entscheidungsregel auf eine andere Aufgabe.

## Laufzeit

- Beide Beispiele sind für CPU und Google Colab dimensioniert.
- Mit `FAST_MODE = True` wird nur der technische Ablauf geprüft.
- Für die fachliche Auswertung `FAST_MODE = False` setzen und alle Zellen neu
  ausführen.
- Auch ein explizites Bayessches Netz oder Monte-Carlo-Dropout ist nicht
  automatisch gut kalibriert. Unsicherheitsbereiche müssen an neuen Daten
  geprüft werden.

## Theorieübungen

- [Tag 17 – Unsicherheit, Kalibrierung und MC-Dropout](%C3%9Cbungen/tag_17.md)
