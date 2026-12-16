# Zeitreihen und Sequenzmodelle

| Notebook | Inhalt |
| --- | --- |
| [01_zeitreihe_trainingssequenzen.ipynb](01_zeitreihe_trainingssequenzen.ipynb) | Erzeugt eine künstliche, verrauschte Sinus-Zeitreihe, teilt sie chronologisch und wandelt sie in überlappende Eingabefenster `X` und Zielwerte `y` um. Interaktive Regler zeigen den Einfluss von Fensterlänge, Rauschen und Trainingsanteil. |
| [02_ar_vorhersage.ipynb](02_ar_vorhersage.ipynb) | Berechnet Ein-Schritt-Prognosen mit einer festen autoregressiven Regel. Interaktive Regler machen Ordnung `p`, Gewichtung, Rauschen und die einzelnen Prognosebeiträge nachvollziehbar. |
| [03_ar_zu_arma.ipynb](03_ar_zu_arma.ipynb) | Trainiert AR- und ARMA-Modelle auf einem chronologischen Trainingsabschnitt. Vergleicht mehrere Fensterlängen `p` und Fehlerordnungen `q` auf einem späteren Testbereich und zeigt die konkreten Eingaben einer Vorhersage. |
| [04_rnn_hidden_state.ipynb](04_rnn_hidden_state.ipynb) | Trainiert ein TensorFlow-`SimpleRNN` auf einer periodischen Zeitreihe für Ein-Schritt-Prognosen. Zeigt die Hidden States eines Fensters, den RNN-Loop und einen fortlaufenden Durchlauf ohne Reset. |
| [05_rnn_ein_und_ausgabeformen.ipynb](05_rnn_ein_und_ausgabeformen.ipynb) | Verwendet denselben Sequenzdatensatz für Sequence-to-Vector-Klassifikation und Sequence-to-Sequence-Rekonstruktion. Zeigt Ziel- und Outputformen sowie beide Ergebnisse am selben Testbeispiel. |
| [06_einfaches_und_gestapeltes_rnn.ipynb](06_einfaches_und_gestapeltes_rnn.ipynb) | Vergleicht ein einfaches mit einem gestapelten RNN für dieselbe Ein-Schritt-Prognose. Bewertet Parameterzahl, Trainingszeit, Training-/Validierungsfehler und Testprognosen. |
| [07_explodierende_gradient_clipping.ipynb](07_explodierende_gradient_clipping.ipynb) | Trainiert ein bewusst empfindliches RNN mit und ohne Gradient Clipping. Zeichnet Loss sowie rohe und tatsächlich angewendete Gradientennormen pro Update. |
| [08_lstm_gates_untersuchen.ipynb](08_lstm_gates_untersuchen.ipynb) | Trainiert eine LSTM auf einer selektiven Merkaufgabe mit kleinen und großen Werten. Zeigt Gradienten und gelernte Gate-Gewichte und rechnet einen vollständigen Testdurchlauf bis zur Ausgabe numerisch nach. |
| [09_gru_update_reset_gate.ipynb](09_gru_update_reset_gate.ipynb) | Untersucht Reset Gate und Update Gate einer GRU mit kontrollierten Gate-Werten. Rechnet vier Einzelszenarien und eine kurze Sequenz vollständig von Hand nach und visualisiert Kandidatenbildung, Update-Beiträge und Hidden States. |
| [10_kausale_dilatierte_faltungen_wavenet.ipynb](10_kausale_dilatierte_faltungen_wavenet.ipynb) | Untersucht kausale und dilatierte Faltungen mit WaveNet. |

## Übungen

- [Aufgabe 1 – Ein- und Ausgabeformen einfacher RNNs](%C3%9Cbungen/01_rnn_ein_und_ausgabeformen.ipynb)
- [Aufgabe 2 – Wettervorhersage mit GRU, LSTM und Fine-Tuning](%C3%9Cbungen/02_wettervorhersage_gru_lstm_tuning.ipynb)
- [Aufgabe 3 – Rekurrente Modelle und WaveNet vergleichen](%C3%9Cbungen/03_wettervorhersage_gru_lstm_wavenet.ipynb)

## Theorieübungen

- [Tag 11 – Zeitreihen, AR/ARMA und erste RNNs](%C3%9Cbungen/tag_11.md)
- [Tag 12 – GRU, LSTM und WaveNet für Wettervorhersagen](%C3%9Cbungen/tag_12.md)
