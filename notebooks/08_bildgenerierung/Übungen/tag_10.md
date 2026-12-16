# Theorieübung zu Tag 10 – GANs, Diffusion, Inpainting und Prompt-Experimente

Beispiele – [Ein GAN trainieren: Fashion-MNIST erzeugen](../01_gan_fashion_mnist.ipynb), [Diffusion, U-Net und Text-Embeddings – lokal Bilder erzeugen](../02_diffusion_unet_embeddings_lokal.ipynb), [Bildgenerierung über die OpenAI API](../03_openai_api_bildgenerierung.ipynb), [Inpainting: Einen maskierten Bildbereich mit Diffusion ergänzen](../04_inpainting_bild_maske_diffusion.ipynb)

Übungen – [Kontrolliertes Prompt-Experiment für Bildgenerierung](01_prompt_experiment.ipynb)

## GANs

1. Welche Eingabe erhält der Generator im Fashion-MNIST-Beispiel und welche Ausgabe soll er erzeugen?
2. Welche Beispiele bekommt der Diskriminator während seines Trainings zu sehen?
3. Was bedeutet Mode Collapse beim Training eines GAN?
4. Welche Ziele haben Generator und Diskriminator in der klassischen GAN-Formulierung?
5. Warum zieht der Generator beim Training unterschiedliche Zufallsvektoren aus einem latenten Raum?

## Diffusion

6. Welche Rolle spielt Rauschen im Vorwärtsprozess und welche Rolle spielt die gelernte Vorhersage im Rückwärtsprozess?
7. Warum läuft Stable Diffusion in einem latenten Bildraum?
8. Wie beeinflusst ein Text-Embedding das Entrauschen im U-Net?
9. Welche Wirkung hat der Scheduler auf die Folge der Entrauschungsschritte?
10. Was bestimmt der Zufallsseed bei der Wahl der anfänglichen Latents?

## Inpainting

11. Welche Information gibt eine Inpainting-Maske für jede Bildposition vor?
12. Welche Informationen über Bild und Maske erhält das Inpainting-U-Net zusätzlich zu den verrauschten Latents?
13. Woraus setzen sich die neun Eingangskanäle im gezeigten Inpainting-Modell zusammen?
14. Wie unterscheidet sich Inpainting von einer Bild-zu-Bild-Generierung, die das ganze Bild ändern darf?
15. Warum wird beim Stable-Diffusion-Inpainting die Maske auf die räumliche Auflösung der Latents gebracht?

## Textkonditionierung und Prompting

16. Welche unterschiedlichen Informationen können Motiv, Stil und Lichtbeschreibung im Prompt liefern?
17. Wie werden Text-Tokens für die Bildgenerierung in eine numerische Repräsentation umgewandelt?
18. Was ist der Unterschied zwischen einem negativen Prompt und einer Inpainting-Maske?
19. Welche Rolle spielt die Guidance Scale bei der Gewichtung textbedingter und unbedingter Vorhersagen?
20. Warum kann eine Diffusionspipeline für denselben Prompt unterschiedliche Bilder erzeugen?
