# Theorieübung zu Tag 08 – Checkpoints, Transfer Learning und Vision Transformer

Beispiele – [Modelle speichern und laden, auch mit Custom-Modulen](../11_modelle_speichern_laden_custom_pytorch.ipynb), [Transfer Learning mit CIFAR-10](../13_transfer_learning_head_ersetzen.ipynb), [Vision Transformer: vom Bild zur Vorhersage](../14_vision_transformer_bildklassifikation.ipynb)

Übungen – [Modell speichern, laden und reproduzierbar machen](04_speichern_laden_custom.ipynb), [Eigenes Bildmodell mit Transfer Learning](05_transfer_eigene_bilder.ipynb)

## PyTorch-Checkpoints

1. Welche Informationen liefert `state_dict()` über ein trainiertes Modell?
2. Welche Architektur und welche Zusatzinformationen müssen Sie beim Wiedereinlesen am Beispiel einer eigenen Aktivierung kennen?
3. Was müssen Sie speichern, wenn Sie beim nächsten Start mit demselben Optimizer-Zustand weitertrainieren wollen?
4. Warum kann Dropout beim Laden eines Modells zu wechselnden Vorhersagen führen, wenn das Modell im Trainingsmodus bleibt?
5. Welche Rolle spielen `model.eval()` und `map_location` für die Wiederverwendung des Checkpoints?

## Transfer Learning

6. Welche Schicht ersetzen Sie bei einem vortrainierten ResNet, wenn Ihre eigenen Bilder andere Klassen haben?
7. Welche Parameter können weitertrainiert werden, wenn der Backbone eingefroren ist?
8. Was unterscheidet Feature Extraction mit eingefrorenem Backbone von Fine-Tuning?
9. Warum können die Normalisierungswerte des vortrainierten Modells trotz eigener Bilder wichtig sein?
10. Warum verwendet man für einen neuen Klassifikationskopf häufig eine andere Lernrate als für den vortrainierten Backbone?

## Vision Transformer

11. Wie viele Bildpatches erzeugt ein ViT bei 224×224 Pixeln und einer Patchkante von 16 Pixeln?
12. Welche Information ergänzen Positions-Embeddings nach der Patch-Aufteilung?
13. Wofür verwendet das gezeigte ViT das CLS-Token?
14. Aus welchem Token kommt die Query einer CLS-Attention-Karte und welche Tokens liefern die Keys?
15. Wo gehen die Values in die Rechnung ein und warum zeigt die Karte üblicherweise die Attention-Gewichte?

## ViT-Klassifikation und Attention-Gewichte

16. Was unterscheidet die Logits des Klassifikationskopfs von den Softmax-Werten für die Klassen?
17. Warum können in den Top 5 eines vortrainierten ViT nur Klassen aus seinem Trainingsvokabular vorkommen?
18. Worin unterscheiden sich Self-Attention über Bildpatches und ein lokaler Faltungsfilter?
19. Warum erreichen mehr Attention-Köpfe bei gleicher Einbettungsbreite jeweils eine kleinere Dimension pro Kopf?
20. Warum steigt der Speicherbedarf der gewöhnlichen Self-Attention quadratisch mit der Anzahl der Patches?
