# Neuronale Netze und Training

Neuron, MLP, Keras, PyTorch, Optimierer, Regularisierung und Custom Training Loops.

Notebooks mit dem Abschnitt **Keras-Backend wählen** starten mit TensorFlow. Setzen Sie `os.environ["KERAS_BACKEND"]` dort auf `"torch"`, starten Sie den Kernel neu und führen Sie alle Zellen von oben aus, um dieselbe Keras-API mit PyTorch zu verwenden. Die [Übung zum Backend-Wechsel](%C3%9Cbungen/04_keras_backend_wechsel.ipynb) führt beide Läufe am selben MLP vor.

| Nr. | Notebook | Fokus |
| --- | --- | --- |
| 01 | [01_neuron_scratch_klassifikation.ipynb](01_neuron_scratch_klassifikation.ipynb) | Ein einzelnes Neuron von Hand bauen, manuell tunen und per Gradientenabstieg trainieren |
| 02 | [02_gradient_descent_visualisierung.ipynb](02_gradient_descent_visualisierung.ipynb) | Loss-Kurve, Abstiegsweg und Effekt der Lernrate |
| 03 | [03_lokale_minima_lernrate.ipynb](03_lokale_minima_lernrate.ipynb) | Nichtkonvexe Loss-Landschaft, lokale Minima und Lernrate |
| 04 | [04_keras_einstieg_training.ipynb](04_keras_einstieg_training.ipynb) | Keras-Modelle mit Sequential und Functional API bauen, mit getrennten Datensplits trainieren und testen |
| 05 | [05_mlp_dense_hyperparameter.ipynb](05_mlp_dense_hyperparameter.ipynb) | MLP-Aufbau und wichtige `Dense`-Hyperparameter |
| 06 | [06_aktivierungsfunktionen.ipynb](06_aktivierungsfunktionen.ipynb) | ReLU, Sigmoid, tanh und Leaky ReLU vergleichen |
| 07 | [07_batchnorm_dropout.ipynb](07_batchnorm_dropout.ipynb) | Batch Normalization und Dropout gegen instabiles Training/Overfitting |
| 08 | [08_skip_connections_functional_api.ipynb](08_skip_connections_functional_api.ipynb) | Skip Connections mit der Functional API |
| 09 | [09_initialisierungen.ipynb](09_initialisierungen.ipynb) | Random, Glorot, He und Orthogonal vergleichen |
| 10 | [10_loss_regularisierung.ipynb](10_loss_regularisierung.ipynb) | Loss in `compile`, Loss-Optionen und L1/L2-Regularisierung |
| 11 | [11_optimierung_lr_scheduler_early_stopping.ipynb](11_optimierung_lr_scheduler_early_stopping.ipynb) | SGD, Momentum, RMSprop, Adam, Lernratenplan, Warmup und Early Stopping |
| 12 | [12_batchsize_epochen.ipynb](12_batchsize_epochen.ipynb) | Batch Size, Epochen und Overfitting im Trainingsverlauf |
| 13 | [13_modelle_speichern_laden.ipynb](13_modelle_speichern_laden.ipynb) | Finale Modelle, bestes Modell per Checkpoint speichern, laden und prüfen |
| 14 | [14_tensorflow_grundlagen_cpu_gpu.ipynb](14_tensorflow_grundlagen_cpu_gpu.ipynb) | TensorFlow als Rechenbibliothek, Tensoren, Autodiff, `tf.function` und CPU/GPU-Vergleich in Colab |
| 15 | [15_custom_training_loop_gradient_tape.ipynb](15_custom_training_loop_gradient_tape.ipynb) | Kompletter Custom Training Loop mit `tf.GradientTape`, Metriken und Gradienteninspektion |
| 16 | [16_eigene_metriken_aktivierungen_losses.ipynb](16_eigene_metriken_aktivierungen_losses.ipynb) | Eigene Aktivierungsfunktion, eigene Loss-Funktion, eigene Keras-Metrik und Serialisierung |
| 17 | [17_optimizer.ipynb](17_optimizer.ipynb) | Gradient Descent, Momentum, RMSprop und Adam mit internen Zuständen und interaktiven Pfaden verstehen |
| 18 | [18_tensorboard_lernraten_tensorflow.ipynb](18_tensorboard_lernraten_tensorflow.ipynb) | Zwei Lernraten mit TensorFlow/Keras vergleichen. Der Callback protokolliert die Metriken automatisch. |
| 19 | [19_tensorboard_lernraten_pytorch.ipynb](19_tensorboard_lernraten_pytorch.ipynb) | Zwei Lernraten mit PyTorch vergleichen. Der Trainingsloop protokolliert die Metriken über `SummaryWriter`. |
| 20 | [20_pytorch_mlp_training.ipynb](20_pytorch_mlp_training.ipynb) | Ein PyTorch-MLP als eigene Modellklasse bauen und mit DataLoader, Trainingsloop, Validierung und Checkpoint trainieren. Trainingskurven und Testbilder direkt ansehen. |

## Übungen

| Übung | Notebook | Fokus |
| --- | --- | --- |
| 01 | [01_tensorflow_basics_ohne_training.ipynb](%C3%9Cbungen/01_tensorflow_basics_ohne_training.ipynb) | TensorFlow-Basics, Tensorformen, Forward Pass, Loss und Gradienten ohne `model.fit` |
| 02 | [02_fashion_mnist_modellwahl.ipynb](%C3%9Cbungen/02_fashion_mnist_modellwahl.ipynb) | Datensatz untersuchen, Baseline bauen, mehrere Keras-Modelle vergleichen und ein finales Modell auswählen |
| 03 | [03_online_titanic_custom_keras.ipynb](%C3%9Cbungen/03_online_titanic_custom_keras.ipynb) | Freies Online-Dataset im Kaggle-Einsteigerstil, Tabular-Preprocessing und eigene Keras-Bausteine |
| 04 | [04_keras_backend_wechsel.ipynb](%C3%9Cbungen/04_keras_backend_wechsel.ipynb) | Ein MLP mit TensorFlow und PyTorch als Keras-Backends trainieren und die Testwerte vergleichen |

TFRecords, Datenaufbereitung und Streaming stehen im Set [Datenpipelines](../03_datenpipelines/README.md).

## Theorieübungen

- [Tag 03 – Neuron, Gradienten und Einstieg in Keras](%C3%9Cbungen/tag_03.md)
- [Tag 04 – Netze trainieren und mit TensorBoard protokollieren](%C3%9Cbungen/tag_04.md)
- [Tag 05 – Datenpipelines, eigene Trainingslogik und Checkpoints](../03_datenpipelines/%C3%9Cbungen/tag_05.md)
