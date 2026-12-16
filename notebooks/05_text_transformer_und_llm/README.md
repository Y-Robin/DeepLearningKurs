# Textverarbeitung, Transformer und LLMs

Die Beispiele führen von Textrepräsentationen über rekurrente Sprachmodelle und Attention bis zu vortrainierten LLMs.

| Notebook | Inhalt |
| --- | --- |
| [00_daten_und_modelle_vorbereiten.ipynb](00_daten_und_modelle_vorbereiten.ipynb) | Lädt alle externen Datensätze und Modellartefakte nur dann, wenn sie im gemeinsamen Projekt-Cache noch fehlen. |
| [01_preprocessing_und_tokenisierung.ipynb](01_preprocessing_und_tokenisierung.ipynb) | Vollständiger Weg von Rohtext über Normalisierung, Zeichen-, Wort- und Qwen-Subword-Tokenisierung bis zu Vokabular, Token-IDs, Padding, Truncation und PyTorch-Batch-Tensor. |
| [02_bow_tfidf_pytorch.ipynb](02_bow_tfidf_pytorch.ipynb) | Vergleicht Bag of Words und TF-IDF auf IMDb und trainiert für beide Repräsentationen eine transparente logistische Regression mit PyTorch. |
| [03_embeddings_from_scratch.ipynb](03_embeddings_from_scratch.ipynb) | Baut ein Trainingsvokabular auf, füllt variable Token-ID-Sequenzen auf und trainiert Embeddings gemeinsam mit einem maskierten Mean-Pooling-Klassifikator. |
| [04_rnn_lstm_gru_vergleich.ipynb](04_rnn_lstm_gru_vergleich.ipynb) | Vergleicht RNN, LSTM und GRU auf derselben Textaufgabe. |
| [05_char_lm_und_decoding.ipynb](05_char_lm_und_decoding.ipynb) | Trainiert ein Zeichen-Sprachmodell und vergleicht Decoding-Strategien. |
| [06_seq2seq_gru_uebersetzung.ipynb](06_seq2seq_gru_uebersetzung.ipynb) | Trainiert einen transparenten GRU-Encoder-Decoder für Deutsch–Englisch-Übersetzung mit Teacher Forcing, Greedy Decoding und kleiner SacreBLEU-Auswertung. |
| [07_attention_und_visualisierung.ipynb](07_attention_und_visualisierung.ipynb) | Macht Attention-Gewichte bei der Übersetzung sichtbar. |
| [08_decoder_transformer_from_scratch.ipynb](08_decoder_transformer_from_scratch.ipynb) | Implementiert einen kleinen kausalen Zeichen-Transformer mit eigener Scaled-Dot-Product- und Multi-Head-Attention, trainiert ihn auf Tiny Shakespeare und vergleicht Decoding-Strategien. |
| [09_pretrained_llm_prompting.ipynb](09_pretrained_llm_prompting.ipynb) | Lädt ein kleines vortrainiertes Qwen-Instruct-Modell, nutzt dessen Chat-Template und demonstriert einzelne Anfragen sowie einen kurzen Dialogverlauf. |
| [10_lora_rag_und_tool_loop.ipynb](10_lora_rag_und_tool_loop.ipynb) | Zeigt an einem kurzen, messbaren Formatbeispiel LoRA, erzeugt eine kleine PDF mit fiktivem Wissen für RAG und führt eine JSON-validierte Suchschleife aus. |

`data_cache/` enthält die Datensätze für Beispiele und Übungen. Modellgewichte und Tokenizer liegen im Repo-Stamm unter `saved_models/huggingface/`, trainierte LoRA-Adapter unter `saved_models/adapters/`. Git ignoriert diese Ordner.

## Übungen

- [Übung 01: Sternebewertung als Regression](%C3%9Cbungen/01_sentiment_benchmark.ipynb)
- [Übung 02: Reviewtitel und Schlüsselphrasen generieren](%C3%9Cbungen/02_seq2seq_mit_attention.ipynb)
- [Übung 03: Ein Qwen-Agent mit ausführbaren Python-Tools](%C3%9Cbungen/03_qwen_python_code_agent.ipynb)

## Theorieübungen

- [Tag 13 – Textvorverarbeitung, Embeddings und Sentiment](%C3%9Cbungen/tag_13.md)
- [Tag 14 – Sprachmodelle, Seq2Seq und Attention](%C3%9Cbungen/tag_14.md)
- [Tag 15 – Vortrainierte LLMs, LoRA, RAG und Tools](%C3%9Cbungen/tag_15.md)
