# Tag 13–15 – Deep Learning für Textverarbeitung

Die Notebooks dieses Kursblocks führen von der transparenten Textvorverarbeitung
über klassische neuronale Sequenzmodelle bis zu vortrainierten
Transformer-Modellen. Die Unterordner für die einzelnen Unterrichtstage bleiben
getrennt, damit die Materialien schrittweise ergänzt werden können.

| Tag | Notebook | Inhalt |
| --- | --- | --- |
| 13–15 | `01_daten_fuer_tag_13_bis_15_vorbereiten.ipynb` | Lädt alle externen Datensätze und Modellartefakte nur dann, wenn sie im gemeinsamen Projekt-Cache noch fehlen. |
| 13 | `tag_13/01_tag_13_preprocessing_und_tokenisierung.ipynb` | Vollständiger Weg von Rohtext über Normalisierung, Zeichen-, Wort- und Qwen-Subword-Tokenisierung bis zu Vokabular, Token-IDs, Padding, Truncation und PyTorch-Batch-Tensor. |
| 13 | `tag_13/02_tag_13_bow_tfidf_pytorch.ipynb` | Vergleicht Bag of Words und TF-IDF auf IMDb und trainiert für beide Repräsentationen eine transparente logistische Regression mit PyTorch. |
| 13 | `tag_13/03_tag_13_embeddings_from_scratch.ipynb` | Baut ein Trainingsvokabular auf, paddert variable Token-ID-Sequenzen und trainiert Embeddings gemeinsam mit einem maskierten Mean-Pooling-Klassifikator. |
| 14 | `tag_14/06_tag_14_seq2seq_gru_uebersetzung.ipynb` | Trainiert einen transparenten GRU-Encoder-Decoder für Deutsch–Englisch-Übersetzung mit Teacher Forcing, Greedy Decoding und kleiner SacreBLEU-Auswertung. |
| 14 | `tag_14/08_tag_14_decoder_transformer_from_scratch.ipynb` | Implementiert einen kleinen kausalen Zeichen-Transformer mit eigener Scaled-Dot-Product- und Multi-Head-Attention, trainiert ihn auf Tiny Shakespeare und vergleicht Decoding-Strategien. |
| 15 | `tag_15/09_tag_15_pretrained_llm_prompting.ipynb` | Lädt ein kleines vortrainiertes Qwen-Instruct-Modell, nutzt dessen Chat-Template und demonstriert einzelne Anfragen sowie einen kurzen Dialogverlauf. |
| 15 | `tag_15/10_tag_15_lora_rag_und_tool_loop.ipynb` | Zeigt an einem kurzen, messbaren Formatbeispiel LoRA, erzeugt eine kleine PDF mit fiktivem Wissen für RAG und führt eine JSON-validierte Suchschleife aus. |

## Struktur

```text
Day_13_15/
├── 01_daten_fuer_tag_13_bis_15_vorbereiten.ipynb
├── README.md
├── tag_13/
│   ├── 01_tag_13_preprocessing_und_tokenisierung.ipynb
│   ├── 02_tag_13_bow_tfidf_pytorch.ipynb
│   └── 03_tag_13_embeddings_from_scratch.ipynb
├── tag_14/
│   ├── 06_tag_14_seq2seq_gru_uebersetzung.ipynb
│   └── 08_tag_14_decoder_transformer_from_scratch.ipynb
├── tag_15/
│   ├── 09_tag_15_pretrained_llm_prompting.ipynb
│   └── 10_tag_15_lora_rag_und_tool_loop.ipynb
├── Übungen/
│   └── loesungen/
└── data_cache/
```

Der Ordner `data_cache/` enthält wiederverwendbare Downloads von Hugging Face
und wird nicht versioniert. Das vorhandene Notebook ist im `FAST_MODE`
vollständig auf CPU oder CUDA ausführbar.
