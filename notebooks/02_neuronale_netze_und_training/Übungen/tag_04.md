# Theorieübung zu Tag 04 – Netze trainieren und mit TensorBoard protokollieren

Beispiele – [Batch Normalization und Dropout](../07_batchnorm_dropout.ipynb), [Skip Connections mit Functional API](../08_skip_connections_functional_api.ipynb), [Initialisierung](../09_initialisierungen.ipynb), [Loss-Funktionen und Regularisierung](../10_loss_regularisierung.ipynb), [Optimierung, Lernratenpläne und Callbacks](../11_optimierung_lr_scheduler_early_stopping.ipynb), [Batch Size, Epochen und Overfitting](../12_batchsize_epochen.ipynb), [Optimierer verstehen: Gradient Descent, Momentum, RMSprop und Adam](../17_optimizer.ipynb), [Lernraten mit TensorFlow/Keras und TensorBoard vergleichen](../18_tensorboard_lernraten_tensorflow.ipynb), [Lernraten mit PyTorch und TensorBoard vergleichen](../19_tensorboard_lernraten_pytorch.ipynb)

Übungen – [Fashion-MNIST untersuchen und ein gutes Keras-Modell auswählen](02_fashion_mnist_modellwahl.ipynb)

## Netzarchitektur und Regularisierung

1. Wie unterscheidet sich Dropout im Trainingsmodus vom Verhalten bei der Inferenz?
2. Welche Statistik verwendet Batch Normalization im Inferenzmodus?
3. Welche Shapes müssen bei einer additiven Skip Connection zusammenpassen?
4. Wie kann eine ungeeignete Initialisierung die Größen von Aktivierungen über viele Schichten verändern?
5. Was bestraft eine L2-Regularisierung direkt und wie kann sich das auf das Modell auswirken?

## Trainingsentscheidungen

6. Wie unterscheiden sich Batchgröße und Anzahl der Epochen?
7. Wie viele Optimizer-Schritte hat eine Epoche mit 1000 Beispielen bei Batchgröße 100?
8. Welche Änderung erwarten Sie, wenn ein Lernraten-Scheduler die Lernrate nach einem Plateau reduziert?
9. Was unterscheidet einen Hyperparameter wie die Lernrate von einem gelernten Gewicht?
10. Wie unterscheiden sich Momentum und eine adaptive Lernrate wie bei Adam?

## Daten in TensorBoard

11. Was ist ein TensorBoard-Run und welche Daten kann er enthalten?
12. Was unterscheidet eine protokollierte skalare Metrik von einem protokollierten Histogramm?
13. Welche Werte bilden ein Gewichtshistogramm und welche Werte bilden ein Aktivierungshistogramm?
14. Was bedeutet im TensorBoard-Logging ein Schritt, und wie kann er sich von einer Epoche unterscheiden?
15. Welche Teile eines Rechenablaufs beschreibt ein Modellgraph?

## Logging und Projector

16. Welche Daten schreibt der Keras-TensorBoard-Callback am Epochenende und welche Daten werden für den Projector separat gespeichert?
17. Welche Informationen übergibt die PyTorch-Variante beim Aufruf von `add_scalar`?
18. Was stellt ein Punkt im Projector dar und wie entsteht seine Position in zwei oder drei Dimensionen?
19. Was unterscheidet ein Embedding im ursprünglichen Merkmalsraum von dessen Projektion auf zwei Dimensionen?
20. Wozu dienen Metadaten wie Klassenlabels bei einem Embedding im Projector?
