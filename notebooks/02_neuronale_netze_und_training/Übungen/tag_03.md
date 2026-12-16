# Theorieübung zu Tag 03 – Neuron, Gradienten und Einstieg in Keras

Beispiele – [Ein Neuron von Scratch](../01_neuron_scratch_klassifikation.ipynb), [Gradient Descent visualisieren](../02_gradient_descent_visualisierung.ipynb), [Lokale Minima, Lernrate und Decay](../03_lokale_minima_lernrate.ipynb), [TensorFlow/Keras Einstieg](../04_keras_einstieg_training.ipynb), [MLP und Dense-Hyperparameter](../05_mlp_dense_hyperparameter.ipynb), [Aktivierungsfunktionen](../06_aktivierungsfunktionen.ipynb), [TensorFlow Grundlagen: Rechnen, Graphen, CPU und GPU](../14_tensorflow_grundlagen_cpu_gpu.ipynb)

Übungen – [TensorFlow-Basics ohne Modelltraining](01_tensorflow_basics_ohne_training.ipynb)

## Vom Tensor zum Neuron

1. Welche Achsen hat ein Eingabetensor mit 32 Beispielen und 5 Merkmalen?
2. Welche Aufgabe hat der Bias, wenn alle Eingabewerte null sind?
3. Was ist bei Gewichten (2, −1), Eingabe (3, 4) und Bias 0,5 der Wert vor der Aktivierung?
4. Wie entsteht aus dem Verhalten vieler Neuronen eine Schicht?
5. Warum bleiben gestapelte Dense-Schichten ohne nichtlineare Aktivierung insgesamt eine affine Abbildung?

## Gradientenabstieg

6. Was zeigt das Vorzeichen einer Ableitung für den nächsten Gradientenschritt an?
7. Wie groß ist die Änderung eines Parameters bei Gradient 3 und Lernrate 0,1?
8. Warum kann Gradientenabstieg bei einer zu hohen Lernrate um ein Minimum oszillieren?
9. Worin unterscheidet sich ein flaches Plateau von einem lokalen Minimum in der Loss-Funktion?
10. Warum kann eine nichtkonvexe Zielfunktion je nach Initialisierung zu unterschiedlichen Lösungen führen?

## Keras und MLP

11. Welche Angaben gehören in den Modellaufbau, welche in `compile` und welche in `fit`?
12. Welche Ausgabeschicht passt zu einer binären Klassifikation und welche zu drei sich ausschließenden Klassen?
13. Warum kann bei ganzzahligen Klassenlabels eine sparse Cross-Entropy verwendet werden?
14. Wie viele Parameter besitzt eine Dense-Schicht mit 5 Eingängen und 4 Ausgaben einschließlich Bias?
15. Welche Auswirkung hat eine breitere Dense-Schicht auf Kapazität und Parameterzahl?

## Tensoren und Broadcasting

16. Welche Form hat der Mittelwert pro Merkmal für einen Batch der Form (32, 5), wenn die Batchdimension erhalten bleibt?
17. Welche Regeln erlauben Broadcasting bei der Subtraktion eines Tensors der Form (1, 5) von einem Tensor der Form (32, 5)?
18. Welche Achse würden Sie reduzieren, um einen Wert pro Beispiel zu erhalten?
19. Wofür steht der Datentyp eines Tensors und wie unterscheidet er sich von dessen Shape?
20. Was unterscheidet elementweise Multiplikation von Matrixmultiplikation?
