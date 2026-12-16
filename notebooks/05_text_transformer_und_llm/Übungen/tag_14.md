# Theorieübung zu Tag 14 – Sprachmodelle, Seq2Seq und Attention

Beispiele – [Zeichen-Sprachmodell und Decoding](../05_char_lm_und_decoding.ipynb), [Deutsch–Englisch-Übersetzung mit Seq2Seq-GRU](../06_seq2seq_gru_uebersetzung.ipynb), [Attention und Visualisierung](../07_attention_und_visualisierung.ipynb), [Kausaler Decoder-Transformer von Grund auf](../08_decoder_transformer_from_scratch.ipynb)

Übungen – [Reviewtitel und Schlüsselphrasen generieren](02_seq2seq_mit_attention.ipynb)

## Sprachmodell und Decoding

1. Wie entsteht aus einer Textsequenz das Eingabe-Ziel-Paar für Next-Token-Training?
2. Wodurch unterscheiden sich Greedy Decoding und Sampling am nächsten Zeitschritt?
3. Was ändern Temperatur und Top-k an der Token-Auswahl?
4. Welche Folgen kann es haben, wenn ein generatives Modell fast immer dieselbe häufige Fortsetzung auswählt?
5. Warum kann höhere Temperatur die Token-Wahrscheinlichkeiten gleichmäßiger verteilen?

## Übersetzungsmodell

6. Was gibt der Encoder an den Decoder weiter, wenn das Seq2Seq-Modell keine Attention nutzt?
7. Welche Eingabe erhält der Decoder im nächsten Trainingsschritt unter Teacher Forcing?
8. Welche Eingabe erhält er bei der freien Generierung in demselben Schritt?
9. Wann und warum beendet ein Decoder seine Ausgabe mit einem EOS-Token?
10. Welche Aufgabe erfüllt ein BOS-Token zu Beginn des Decodings?

## Attention und Transformer

11. Welche unterschiedlichen Rollen spielen Query, Key und Value in der Attention?
12. Auf welcher Achse werden die Attention-Scores normalisiert?
13. Wie entsteht aus Attention-Gewichten und Value-Vektoren ein Kontextvektor?
14. Welche Verbindungen sperrt eine kausale Maske in einem Decoder-Transformer?
15. Welche Information benötigt der Decoder zusätzlich zu Token-Embeddings, damit er die Reihenfolge der Eingabe unterscheiden kann?

## Seq2Seq mit Attention

16. Wodurch unterscheidet sich Encoder-Decoder-Attention von Self-Attention im Decoder?
17. Warum muss ein Seq2Seq-Modell mit Attention die gesamte Eingabe nicht in einen einzigen festen Vektor komprimieren?
18. Warum maskiert Attention die Padding-Positionen einer Eingabesequenz?
19. Wie unterscheidet sich der Zugriff auf Encoder-Zustände zwischen zwei verschiedenen Ausgabezeitschritten?
20. Worin unterscheiden sich eine kausale Maske und eine Padding-Maske?
