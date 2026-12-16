# Theorieübung zu Tag 07 – CNN-Training, Augmentation und Modellinterpretation

Beispiele – [Ein CNN einfach bauen und trainieren](../07_cnn_einfach_bauen_trainieren.ipynb), [Hyperparameter-Tuning und Performance](../08_hyperparameter_gridsearch_performance.ipynb), [Augmentation und Regularisierung mit CIFAR-10](../09_augmentation_regularisierung_lokale_bilder.ipynb), [Skip Connections direkt und als Residual Block](../10_skip_connections_direkt_und_resblock_trainiert.ipynb), [XAI an einem spurious Feature in CIFAR-10](../12_xai_overfitting_spurious_logo.ipynb)

Übungen – [CNN trainieren und Hyperparameter testen](02_cnn_training_gridsearch.ipynb), [Augmentation, Regularisierung und XAI](03_augmentation_regularisierung_xai.ipynb)

## CNN trainieren

1. Was lernt ein CNN in frühen Schichten, das spätere Schichten kombinieren können?
2. Warum kann stärkeres Pooling die Parameterzahl eines CNNs mit Flatten und anschließendem Dense-Kopf verringern?
3. Was ist Underfitting und warum kann geringe Modellkapazität dazu beitragen?
4. Welche Parameter in einem CNN werden gelernt und welche Einstellungen werden vor dem Training gewählt?
5. Wie beeinflusst eine Skip Connection den Informations- und Gradientenfluss bei tiefen CNNs?

## Grid Search

6. Welche Rolle spielen Validierungsdaten bei der Grid Search?
7. Wie viele Kombinationen entstehen aus drei Lernraten, zwei Batchgrößen und zwei Filterzahlen?
8. Was unterscheidet eine Grid Search von einer Random Search?
9. Welche Komponenten eines CNN-Trainings hängen typischerweise vom Zufallsseed ab?
10. Warum wächst die Zahl der Tests bei einer vollständigen Grid Search mit jeder zusätzlichen Suchdimension?

## Augmentation

11. Warum kann eine horizontale Spiegelung für manche Aufgaben das ursprüngliche Klassenlabel ungültig machen?
12. Warum verwendet man für den üblichen Modellvergleich eine feste, deterministische Vorverarbeitung der Validierungsbilder?
13. Worin unterscheiden sich geometrische und fotometrische Bildaugmentation?
14. Wie unterscheiden sich Augmentation und Dropout in ihrer Wirkung auf einen Trainingsschritt?
15. Welche Schwierigkeiten entstehen, wenn dieselbe Aufnahme und ihre Augmentation in verschiedenen Splits liegen?

## Modellinterpretation und Scheinkorrelation

16. Was ist eine Scheinkorrelation und warum kann ein Logo im Trainingssatz als Ersatz für das Klassenmerkmal dienen?
17. Warum kann ein Modell, das ein Hintergrundsignal gelernt hat, bei anderer Bildgestaltung schlechter generalisieren?
18. Wofür steht die Gradienteninformation in einem Modellinterpretationsverfahren wie Grad-CAM?
19. Worin unterscheidet sich eine lokale von einer globalen Modellerklärung?
20. Warum sagt eine hervorgehobene Region in einer Heatmap allein wenig über einen kausalen Einfluss auf die Vorhersage aus?
