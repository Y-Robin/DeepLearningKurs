# Theorieübung zu Tag 02 – Klassifikation, Validierung und Clustering

Beispiele – [Klassifikation, Verteilungen, ROC und Confusion Matrix](../03_klassifikation_metriken.ipynb), [Training, Validierung, Test und Kreuzvalidierung](../04_train_valid_test_kreuzvalidierung.ipynb), [Training, Loss, Bias-Variance und Regularisierung](../05_training_loss_regularisierung.ipynb), [Unüberwachtes Lernen und Clustering](../06_unueberwachtes_lernen_clustering.ipynb)

Übungen – [Überwachtes Lernen - Klassifikation mit einem linearen Modell](02_klassifikation_supervised.ipynb)

## Klassifikation

1. Welche Größe gibt die logistische Regression aus, bevor ein Schwellenwert angewendet wird?
2. Was passiert typischerweise mit den falsch negativen Vorhersagen, wenn Sie die Schwelle für die positive Klasse senken?
3. Welchen Unterschied machen die Fragestellungen „Wie viele Alarme stimmen?“ und „Wie viele positive Fälle erkennen wir?“ für die Metrik?
4. Wie hoch ist die Accuracy einer Mehrheitsklassen-Baseline bei 92 negativen und 8 positiven Fällen?
5. Warum sind die Kosten falsch positiver und falsch negativer Klassifikationen je nach Anwendung unterschiedlich?

## Daten aufteilen

6. Wofür verwenden Sie Trainings-, Validierungs- und Testdaten jeweils?
7. Wie hilft Stratifikation bei einem Split mit wenigen positiven Beispielen?
8. Warum muss der Scaler innerhalb jedes Kreuzvalidierungs-Folds auf dessen Trainingsdaten angepasst werden?
9. Warum müssen mehrere Beobachtungen derselben Person beim Split gemeinsam behandelt werden?
10. Was misst die Streuung der Scores zwischen den Folds einer Kreuzvalidierung?

## Generalisierung und Klassifikationsmetriken

11. Was ist Overfitting und wie unterscheidet es sich von Underfitting?
12. Wie werden Precision und Recall aus den Einträgen einer binären Konfusionsmatrix berechnet?
13. Welchen Zielkonflikt kann die Wahl des Klassifikationsschwellenwerts zwischen Precision und Recall erzeugen?
14. Warum kann eine größere Trainingsstichprobe die Varianz eines Modells verringern?
15. Wie kombiniert der F1-Score Precision und Recall?

## Clustering

16. Welche Information nutzt K-Means beim Anpassen, wenn keine Klassenlabels vorliegen?
17. Welchen Einfluss kann ein Merkmal mit viel größerer Skala auf die Cluster haben?
18. Was verändert sich bei einer anderen Wahl von k im selben Datensatz?
19. Warum können zwei Läufe von K-Means unterschiedliche Clusterlabels vergeben, obwohl die Gruppen gleich sind?
20. Warum eignet sich K-Means schlecht für langgestreckte oder ringförmige Gruppen?
