# Theorieübung zu Tag 06 – Bilddaten, Faltungen und Pooling

Beispiele – [PyTorch-Intro: Modell, Loss, Optimizer, Training](../01_intro_pytorch_setup_gpu.ipynb), [Bilder laden, erstellen und Formate verstehen](../02_bilder_laden_erstellen_formate.ipynb), [Bilder als Tensoren in PyTorch](../03_bilder_als_tensoren_pytorch.ipynb), [Filter visualisieren und Feature Maps lesen](../04_filter_visualisieren_featuremaps.ipynb), [Conv2d im Detail: Filter, Aktivierungen, Feature Maps](../05_conv2d_filter_featuremaps_detail.ipynb), [Pooling, Padding und Positionsinvarianz](../06_pooling_methoden_padding_invarianz.ipynb)

Übungen – [Bilddaten, Filter und Pooling](01_bilddaten_filter_pooling.ipynb)

## Bilder als Tensoren

1. Welche Wertebereiche sind bei einem RGB-Bild als Integer und nach einer typischen Float-Normalisierung zu erwarten?
2. Wie wandeln Sie ein Bild der Form (H, W, 3) in die für PyTorch-Faltungen übliche Form mit einer Batchdimension um?
3. Welche Information geht bei der Konvertierung nach Graustufen verloren?
4. Warum müssen RGB- und BGR-Kanäle für die Darstellung unterschiedlich zugeordnet werden?
5. Wie unterscheidet sich die numerische Form eines Tensors von seiner Platzierung auf CPU oder GPU?

## Was ein Filter lernt

6. Warum reagieren horizontale und vertikale Kantenfilter unterschiedlich auf dieselbe Kante?
7. Welche Bedeutung hat ein besonders großer Wert in einer Feature Map?
8. Wie viele Eingabekanäle und wie viele Ausgabekanäle hat eine Faltung mit 16 Filtern für RGB-Bilder?
9. Wie unterscheiden sich fest vorgegebene Filter und trainierbare Filter in ihrer Entstehung?
10. Wie ändert sich die räumliche Ausgabegröße bei einem 3×3-Filter mit Schrittweite 1 für Eingaben der Größe 32×32 mit und ohne Padding von einem Pixel?

## Pooling

11. Welche Ausgaben liefern Max- und Average-Pooling für den 2×2-Ausschnitt mit Werten 1, 2, 3 und 10?
12. Wie ändert sich ein Eingaberaster von 32×32 bei einem 2×2-Pooling mit Schrittweite 2?
13. Wann ist der Maximalwert eines Fensters informativer als dessen Mittelwert?
14. Welche Ortsinformation geht verloren, wenn zwei verschiedene Fenster denselben Maximalwert haben?
15. Warum kann ein Max-Pooling-Fenster invariant gegenüber einer kleinen Verschiebung eines einzelnen Maximums sein?

## Kernel, Padding und Feature Maps

16. Welchen Einfluss hat die Schrittweite auf Ausgabemaße und räumliche Abtastung einer Faltung?
17. Wie verändert Zero Padding die Werte, die ein Kernel am Bildrand erhält?
18. Was unterscheidet einen Kanal einer Feature Map von einem Kanal des Eingabebilds?
19. Wie wächst das Receptive Field bei zwei aufeinanderfolgenden 3×3-Faltungen mit Schrittweite 1?
20. Warum verwenden CNNs dieselben Filtergewichte an verschiedenen Bildpositionen?
