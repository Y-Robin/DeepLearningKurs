# Theorieübung zu Tag 09 – Objekterkennung, YOLO11 und Segmentierung

Beispiele – [Objekterkennung auf echten Bildern mit einfachen Ankern und NMS](../01_objekterkennung_einfache_anker_nms.ipynb), [Semantische Segmentierung mit ResNet-18 und U-Net-Decoder](../02_semantische_segmentierung_resnet_unet.ipynb), [Instanzsegmentierung mit Mask R-CNN](../03_instanzsegmentierung_mask_rcnn.ipynb), [YOLO11: Objekte erkennen und den Detektionskopf verstehen](../04_yolo11_objekterkennung.ipynb)

Übungen – [Eigener Datensatz für Objekterkennung](01_eigene_objekterkennung.ipynb)

## Boxen und Messgrößen

1. Was unterscheidet die Ausgabe eines Bildklassifikators von der eines Objektdetektors?
2. Welche vier Werte benötigt eine Box im Format `xyxy` und in welchem Koordinatensystem werden sie angegeben?
3. Wie berechnen Sie IoU für zwei Boxen, wenn ihre Schnittfläche 20 und ihre Vereinigungsfläche 100 Pixel beträgt?
4. Warum wird bei klassenbezogener NMS eine überlappende Box einer anderen Klasse anders behandelt als eine Box derselben Klasse?
5. Wie ändern sich absolute Boxkoordinaten, wenn Sie ein Bild horizontal spiegeln?

## YOLO11

6. Welche Aufgaben übernehmen Backbone, Neck und Detektionskopf?
7. Wie verbindet C3k2 einen direkt weitergegebenen Teil der Merkmale mit lokal per Faltung verarbeiteten Merkmalen?
8. Welche effektiven Fenstergrößen entstehen durch drei aufeinanderfolgende 5×5-Max-Poolings in SPPF?
9. Welche räumlichen Positionen können sich in C2PSA gegenseitig berücksichtigen und wie helfen Query, Key und Value dabei?
10. Warum ist das 80×80-Raster im Notebook für kleine Objekte interessant und wie unterscheidet es sich vom 20×20-Raster?

## Segmentierung

11. Wie unterscheiden sich die Zielmasken bei semantischer und bei Instanzsegmentierung, wenn sich zwei Personen berühren?
12. Welche räumlichen Details helfen die Skip Connections im U-Net wiederherzustellen?
13. Wofür wird ein ResNet-Encoder im Segmentierungsmodell verwendet?
14. Welche Ausgaben erzeugen Box- und Maskenkopf von Mask R-CNN?
15. Warum ändern Sie bei der Anpassung auf PennFudan sowohl den Boxkopf als auch den Maskenkopf?

## Annotationen und Detektionsausgaben

16. Warum können nahezu identische Serienaufnahmen in Trainings- und Testdaten zu Leakage führen?
17. Welche geometrischen Bedingungen muss eine gültige Box innerhalb ihrer Bildgrenzen erfüllen?
18. Wie unterscheidet sich die Konfidenzschwelle eines Detektors von seiner IoU-Schwelle für NMS?
19. Warum können FPN-Detektoren Feature Maps in mehreren Auflösungen nutzen?
20. Warum liefert eine Bounding Box dieselbe Ausdehnung für unterschiedliche Objektmasken?
