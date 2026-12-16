# Theorieübung zu Tag 15 – Vortrainierte LLMs, LoRA, RAG und Tools

Beispiele – [Ein kleines vortrainiertes LLM ausprobieren](../09_pretrained_llm_prompting.ipynb), [LoRA, RAG und eine kleine Tool-Schleife](../10_lora_rag_und_tool_loop.ipynb)

Übungen – [Ein Qwen-Agent mit ausführbaren Python-Tools](03_qwen_python_code_agent.ipynb)

## Prompting mit einem Chat-Modell

1. Welche Aufgabe übernimmt das Chat-Template beim Formatieren von System-, Nutzer- und Assistentennachrichten?
2. Wozu dient ein Assistenten-Präfix am Ende eines Chat-Prompts?
3. Wie könnte eine präzisere Formatanweisung die Zuverlässigkeit einer strukturierten Ausgabe erhöhen?
4. Worin unterscheiden sich eine im Kontext mitgegebene Anweisung und eine Änderung der Modellgewichte?
5. Warum kann ein langer Dialog an die Kontextgrenze eines Sprachmodells stoßen?

## LoRA

6. Welche Parameter werden beim LoRA-Training aktualisiert?
7. Was steuert der Rang der Low-Rank-Adapter?
8. Warum benötigt ein gespeicherter Adapter beim Laden das passende Basismodell?
9. Warum zerlegt LoRA eine Gewichtsänderung in das Produkt zweier kleinerer Matrizen?
10. Warum lässt sich die LoRA-Gewichtsänderung bei einer linearen Schicht häufig in die Basisgewichte integrieren?

## Retrieval Augmented Generation

11. Welche Schritte liegen zwischen einer Nutzerfrage und dem zusätzlichen Kontext im Prompt?
12. Wie beeinflusst die Chunk-Größe, welche Inhalte gemeinsam zurückgegeben werden?
13. Welche Information liefern die Embeddings bei der Auswahl ähnlicher Textstellen?
14. Worin unterscheidet sich das Retrieval aus Dokumenten vom Generieren neuer Tokens?
15. Warum kann ein Sprachmodell auch mit zusätzlichen Dokumentausschnitten eine unbelegte Antwort erzeugen?

## Tool-Aufrufe

16. Welche Felder muss eine strukturierte Tool-Aktion im Übungsnotebook enthalten?
17. Warum prüft die Anwendung Toolname und Argumente gegen die Liste der erlaubten Aktionen?
18. Was unterscheidet ein Tool-Ergebnis von der Aktion, mit der das Modell dieses Ergebnis angefordert hat?
19. In welchem Schritt erhält das Modell das Resultat des Tools, und wie kann es daraus eine Antwort formulieren?
20. Wodurch unterscheiden sich LoRA und RAG darin, wo zusätzliche aufgabenspezifische Information liegt?
