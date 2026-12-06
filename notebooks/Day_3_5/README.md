# Day 3-5 Notebooks

Die PDF ist als `Day 3` benannt, diese Beispiele sind aber für den zweiten Kursblock gedacht. Die Notebooks sind kleine, einzeln ausführbare Einheiten und folgen den Folien vom Neuron über Gradient Descent bis zu TensorFlow/Keras.

| Nr. | Notebook | Fokus |
| --- | --- | --- |
| 01 | `01_tag_3_5_neuron_scratch_klassifikation.ipynb` | Ein einzelnes Neuron von Hand bauen, manuell tunen und per Gradientenabstieg trainieren |
| 02 | `02_tag_3_5_gradient_descent_visualisierung.ipynb` | Loss-Kurve, Abstiegsweg und Effekt der Lernrate |
| 03 | `03_tag_3_5_lokale_minima_lernrate.ipynb` | Nichtkonvexe Loss-Landschaft, lokale Minima und Lernrate |
| 04 | `04_tag_3_5_keras_einstieg_training.ipynb` | TensorFlow/Keras importieren, Modell bauen, kompilieren, trainieren, evaluieren |
| 05 | `05_tag_3_5_mlp_dense_hyperparameter.ipynb` | MLP-Aufbau und wichtige `Dense`-Hyperparameter |
| 06 | `06_tag_3_5_aktivierungsfunktionen.ipynb` | ReLU, Sigmoid, tanh und Leaky ReLU vergleichen |
| 07 | `07_tag_3_5_batchnorm_dropout.ipynb` | Batch Normalization und Dropout gegen instabiles Training/Overfitting |
| 08 | `08_tag_3_5_skip_connections_functional_api.ipynb` | Skip Connections mit der Functional API |
| 09 | `09_tag_3_5_initialisierungen.ipynb` | Random, Glorot, He und Orthogonal vergleichen |
| 10 | `10_tag_3_5_loss_regularisierung.ipynb` | Loss in `compile`, Loss-Optionen und L1/L2-Regularisierung |
| 11 | `11_tag_3_5_optimierung_lr_scheduler_early_stopping.ipynb` | SGD, Momentum, RMSprop, Adam, Lernratenplan, Warmup und Early Stopping |
| 12 | `12_tag_3_5_batchsize_epochen.ipynb` | Batch Size, Epochen und Overfitting im Trainingsverlauf |
| 13 | `13_tag_3_5_modelle_speichern_laden.ipynb` | Finale Modelle, bestes Modell per Checkpoint speichern, laden und prüfen |
| 14 | `14_tag_3_5_tensorflow_grundlagen_cpu_gpu.ipynb` | TensorFlow als Rechenbibliothek, Tensoren, Autodiff, `tf.function` und CPU/GPU-Vergleich in Colab |
| 15 | `15_tag_3_5_custom_training_loop_gradient_tape.ipynb` | Kompletter Custom Training Loop mit `tf.GradientTape`, Metriken und Gradienteninspektion |
| 16 | `16_tag_3_5_eigene_metriken_aktivierungen_losses.ipynb` | Eigene Aktivierungsfunktion, eigene Loss-Funktion, eigene Keras-Metrik und Serialisierung |
| 17 | `17_tag_3_5_tabular_pipeline_preprocessing_tfrecords.ipynb` | Vollständige Tabular-Pipeline mit Imputation, Normalisierung, Encoding und TFRecords |
| 18 | `18_tag_3_5_dateien_streamen_tfdata.ipynb` | Einzelne Dateien mit `tf.data` streamen, statt alles direkt in den RAM zu laden |
| 19 | `19_tag_3_5_optimizer.ipynb` | Gradient Descent, Momentum, RMSprop und Adam mit internen Zuständen und interaktiven Pfaden verstehen |

## Übungen

| Übung | Notebook | Fokus |
| --- | --- | --- |
| 01 | `Übungen/01_tag_3_5_uebung_tensorflow_basics_ohne_training.ipynb` | TensorFlow-Basics, Tensorformen, Forward Pass, Loss und Gradienten ohne `model.fit` |
| 02 | `Übungen/02_tag_3_5_uebung_daten_preprocessing_dos_donts.ipynb` | Titanic-Datensatz verstehen, Missing Values, Korrelationen, Kategorien, Keras-Preprocessing, Leakage und gespeicherte Pipeline |
| 03 | `Übungen/03_tag_3_5_uebung_fashion_mnist_modellwahl.ipynb` | Datensatz untersuchen, Baseline bauen, mehrere Keras-Modelle vergleichen und ein finales Modell auswählen |
| 04 | `Übungen/04_tag_3_5_uebung_online_titanic_custom_keras.ipynb` | Freies Online-Dataset im Kaggle-Einsteigerstil, Tabular-Preprocessing und eigene Keras-Bausteine |
