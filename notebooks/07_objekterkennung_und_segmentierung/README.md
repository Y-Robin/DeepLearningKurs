# Objekterkennung und Segmentierung

| Notebook | Inhalt |
| --- | --- |
| [00_datensatz_vorbereiten.ipynb](00_datensatz_vorbereiten.ipynb) | Lädt den kleinen Penn-Fudan-Pedestrian-Datensatz einmalig herunter und erzeugt reproduzierbare Splits. |
| [01_objekterkennung_einfache_anker_nms.ipynb](01_objekterkennung_einfache_anker_nms.ipynb) | Erkennt Personen als Bounding Boxes mit einfachen Ankern und NMS. |
| [02_semantische_segmentierung_resnet_unet.ipynb](02_semantische_segmentierung_resnet_unet.ipynb) | Segmentiert Personen pixelweise mit einem vortrainierten ResNet-18-Backbone und einem neuen Decoder. |
| [03_instanzsegmentierung_mask_rcnn.ipynb](03_instanzsegmentierung_mask_rcnn.ipynb) | Erkennt jede Person mit Bounding Box und eigener Pixelmaske – Instanzsegmentierung mit vortrainiertem Mask R-CNN. |
| [04_yolo11_objekterkennung.ipynb](04_yolo11_objekterkennung.ipynb) | Führt einen vortrainierten YOLO11n aus, zeigt die drei Raster des Detektionskopfs und vergleicht zwei Konfidenzschwellen. |

Die Notebooks 01, 02 und 03 setzen jeweils voraus, dass Notebook 00 zuvor ausgeführt wurde. Notebook 03 verwendet dieselben unveränderten Penn-Fudan-Originalmasken wie Notebook 02, behält aber die einzelnen Personen-IDs bei.

## Übungen

- [Eigener Datensatz für Objekterkennung](%C3%9Cbungen/01_eigene_objekterkennung.ipynb)

## Theorieübungen

- [Tag 09 – Objekterkennung, YOLO11 und Segmentierung](%C3%9Cbungen/tag_09.md)
