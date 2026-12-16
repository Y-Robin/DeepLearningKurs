# Theorieübung zu Tag 05 – Datenpipelines, eigene Trainingslogik und Checkpoints

Beispiele – [Komplette Pipeline: Imputation, Normalisierung, Encoding und TFRecords](../01_tabular_pipeline_preprocessing_tfrecords.ipynb), [Daten aus einzelnen Dateien laden, ohne alles in den RAM zu legen](../02_dateien_streamen_tfdata.ipynb), [Modelle speichern und laden](../../02_neuronale_netze_und_training/13_modelle_speichern_laden.ipynb), [Custom Training Loop mit GradientTape](../../02_neuronale_netze_und_training/15_custom_training_loop_gradient_tape.ipynb), [Eigene Metriken, Aktivierungen und Losses](../../02_neuronale_netze_und_training/16_eigene_metriken_aktivierungen_losses.ipynb)

Übungen – [Daten und Vorverarbeitung mit Keras - Dos and Don'ts](01_daten_preprocessing_dos_donts.ipynb), [Online-Dataset im Kaggle-Einsteigerstil mit Custom Keras](../../02_neuronale_netze_und_training/%C3%9Cbungen/03_online_titanic_custom_keras.ipynb)

## Vorverarbeitung

1. Warum brauchen numerische und kategoriale Merkmale unterschiedliche Vorverarbeitung?
2. Auf welchen Daten lernen Sie die Werte zur Imputation und Skalierung?
3. Wofür steht ein reservierter Index für unbekannte Kategorien?
4. Wieso ist eine erst nach dem Zielereignis bekannte Eingabespalte ein Fall von Data Leakage?
5. Was bedeutet Training-Serving Skew bei der Vorverarbeitung?

## Pipelines und Streaming

6. Was ist der Unterschied zwischen einem einzelnen Trainingsbeispiel und einem Mini-Batch?
7. Wofür verwenden Sie `map`, `batch` und `prefetch`?
8. Warum ergibt das Mischen ganzer Batches andere Reihenfolgen als das Mischen einzelner Beispiele vor der Batchbildung?
9. Welche Informationen müssen Sie kennen, um ein Beispiel aus einer TFRecord-Datei wieder als Tensoren auszulesen?
10. Welche Unterschiede gibt es zwischen dem Laden einer ganzen Datei und dem schrittweisen Lesen von Records?

## Eigene Trainingslogik

11. Welche Operationen gehören in den Block von `GradientTape`, damit Sie Gradienten des Loss berechnen können?
12. Welche Aufgabe erfüllt die Loss-Funktion bei der Optimierung und welche Aufgabe erfüllt eine separate Metrik?
13. Was passiert mit den Modellparametern zwischen zwei Forward Passes im Custom Training Loop?
14. Wann muss der Zustand einer aggregierenden Metrik zurückgesetzt werden?
15. Wie unterscheidet sich eine eigene Aktivierungsfunktion von einer eigenen Loss-Funktion im Rechengraphen?

## Modelle speichern und laden

16. Was muss ein Checkpoint speichern, damit Sie ein Training möglichst genau fortsetzen können?
17. Was unterscheidet einen Checkpoint des besten Validierungsstands vom Checkpoint der letzten Epoche?
18. Worin unterscheidet sich ein Modell-Checkpoint von einem Trainingslog?
19. Warum muss die Implementierung einer eigenen Keras-Aktivierung beim Laden eines gespeicherten Modells verfügbar sein?
20. Welchen Vorteil hat es, wenn die Vorverarbeitung Teil des gespeicherten Modells ist?
