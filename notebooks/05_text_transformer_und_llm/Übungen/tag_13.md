# Theorieübung zu Tag 13 – Textvorverarbeitung, Embeddings und Sentiment

Beispiele – [Vom Rohtext zu numerischen Modelleingaben](../01_preprocessing_und_tokenisierung.ipynb), [Bag of Words und TF-IDF mit PyTorch](../02_bow_tfidf_pytorch.ipynb), [Embeddings von Grund auf trainieren](../03_embeddings_from_scratch.ipynb), [Vanilla RNN, LSTM und GRU im Vergleich](../04_rnn_lstm_gru_vergleich.ipynb)

Übungen – [Sternebewertung als Regression](01_sentiment_benchmark.ipynb)

## Tokenisierung

1. Was würde sich beim Einsatz von Wort- gegenüber Subword-Tokenisierung bei einem seltenen zusammengesetzten Wort ändern?
2. Wie gehen Sie mit unbekannten Wörtern bei einem selbst gebauten Wortvokabular um?
3. Was leisten Padding und Truncation jeweils für einen Batch mit Texten verschiedener Länge?
4. Welche Textinformation könnten Sie verlieren, wenn Sie Satzzeichen grundsätzlich entfernen?
5. Wie unterscheiden sich die Arbeitsschritte Tokenisierung und Zuordnung der Token-IDs?

## Bag-of-Words und TF-IDF

6. Welche Information über Wortreihenfolge geht bei Bag-of-Words verloren?
7. Wie unterscheiden sich zwei BoW-Repräsentationen für „gut ist das nicht“ und „nicht gut ist das“, wenn nur einzelne Wörter gezählt werden?
8. Warum erhält ein Wort, das fast in jedem Review vorkommt, bei TF-IDF oft ein geringes Gewicht?
9. Warum passen Sie das Vokabular und die IDF-Statistiken nur auf Trainingsdaten an?
10. Wie kann ein Bigramm helfen, eine kurze Verneinung abzubilden?

## Trainierbare Embeddings

11. Wie ist eine Embedding-Matrix aufgebaut, wenn das Vokabular 5000 Tokens bei 64 Dimensionen enthält?
12. Was wird beim Lookup für eine Token-ID ausgegeben?
13. Warum sollte maskiertes Mean Pooling Padding-Positionen auslassen?
14. Wodurch lernt ein Embedding in der Klassifikationsaufgabe, dass bestimmte Wörter ähnliche Vorhersagen unterstützen?
15. Welche Kurztexte könnten bei einem Modell mit Mean Pooling schwer auseinanderzuhalten sein?

## Sternebewertung

16. Wie wird der MAE für numerische Sternebewertungen berechnet?
17. Wie unterscheiden sich MAE und RMSE in ihrer Reaktion auf wenige sehr große Fehler?
18. Welche konstante Vorhersage minimiert den MAE auf dem Trainingssatz?
19. Was unterscheidet einen TF-IDF-Vektor von der Sequenz aus Embeddings, die eine GRU verarbeitet?
20. Warum können Vorhersagen eines mit MSE trainierten Regressors zwischen zwei häufigen Zielwerten liegen?
