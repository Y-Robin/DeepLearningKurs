# Theorieübung zu Tag 16 – Reinforcement Learning und Agenten für Spiele

Beispiele – [Reinforcement Learning Mini Pong](../00_mini_pong.ipynb), [CartPole: DQN gegen einfaches REINFORCE](../01_cartpole_dqn_reinforce.ipynb), [Eigenes Snake-Spiel mit Vektor-Agent](../02_snake_vektor_agent.ipynb)

Übungen – [Pong mit einem Agenten aus Bilddaten](01_pong_pixel_agent.ipynb)

## Environment und Lernziel

1. Welche Rollen spielen Beobachtung, Aktion, Belohnung und Episode in CartPole?
2. Wie unterscheidet sich die gewünschte langfristige Belohnung von der Belohnung des nächsten Schritts?
3. Woran erkennen Sie bei Gymnasium, ob ein Zustand terminal ist oder eine Episode wegen ihres Zeitlimits abgebrochen wurde?
4. Wie ändert ein kleinerer Diskontierungsfaktor die Bedeutung später Belohnungen?
5. Wie unterscheidet sich eine zufällige Policy grundsätzlich von einer zustandsabhängigen Policy?

## DQN und REINFORCE

6. Was schätzt der DQN für einen Zustand und eine mögliche Aktion?
7. Wofür verwendet DQN einen Replay Buffer?
8. Warum nutzt DQN ein getrenntes Target-Netz für die Zielwerte?
9. Was bewirkt eine abnehmende Explorationsrate bei einer Epsilon-Greedy-Policy?
10. Wie unterscheidet sich die gelernte Ausgabe einer REINFORCE-Policy von den Q-Werten eines DQN?

## Pong und Snake praktisch

11. Welche Zustandsinformationen gehen beim Wechsel vom Snake-Zustandsvektor zu reinen Bilddaten verloren oder müssen neu erschlossen werden?
12. Warum erleichtert das Stapeln mehrerer Pong-Bilder die Abschätzung der Ballgeschwindigkeit?
13. Warum kann ein einzelner Frame für Pong eine nur teilweise beobachtbare Situation liefern?
14. Wie beeinflussen Belohnungen für Zwischenereignisse, welches Verhalten der Agent lernt?
15. Was besagt die Markov-Eigenschaft über den nächsten Zustand bei gegebenem aktuellem Zustand und gegebener Aktion?

## Returns, Exploration und Policy-Gradienten

16. Wie wird ein diskontierter Return aus den Belohnungen einer Episode berechnet?
17. Wie unterscheidet sich Exploration von Exploitation?
18. Warum schätzt REINFORCE seinen Gradienten anhand der von der Policy selbst gesammelten Trajektorien?
19. Welches Problem entsteht bei spärlichen Belohnungen, wenn viele Aktionen vor dem ersten Belohnungssignal liegen?
20. Warum kann eine zustandsabhängige Baseline die Varianz einer Policy-Gradient-Schätzung verringern?
