# Architecture

## Vue d'ensemble

Un seul serveur fait tout : agent, planificateur, bots et petits services. Les autres machines (PC Windows, Mac) y accèdent par Tailscale ou servent de nœuds de calcul ponctuels.

| Brique | Rôle | Pourquoi |
|---|---|---|
| **Gateway** | Reçoit les messages (Discord, desktop, Telegram) et lance des sessions d'agent | Un point d'entrée unique, des sessions isolées par salon |
| **Scheduler** | Exécute des jobs récurrents | Deux modes : *no-agent* (script, sortie envoyée telle quelle) et *agent* (le LLM raisonne) |
| **Skills** | Procédures réutilisables chargées à la demande | Évite de tout mettre dans le prompt système |
| **Mémoire** | Quelques faits stables (profil, environnement) | Injectée à chaque tour, donc volontairement minuscule |
| **Kanban** | File de tâches pour des workers spécialisés | Découper un gros chantier en tâches parallèles, avec revue |
| **Délégation** | Sous-agents isolés avec leur propre contexte | Garde le contexte principal propre |
| **Services perso** | Bots Discord, dashboards, apps web | Chacun est une unité systemd utilisateur |

## Un salon = un contexte

Sur Discord, chaque salon correspond à un sujet (cours, sport, veille, projets). Un job planifié ou une session peut être rattaché à un salon. Les conversations restent donc séparées et le contexte reste petit.

## Flux type : une demande depuis Discord

1. Message dans un salon.
2. La gateway ouvre ou reprend la session de ce salon.
3. L'agent charge les skills pertinents, puis appelle des outils (terminal, navigateur, fichiers).
4. S'il s'agit d'un gros chantier de code, il délègue à un CLI de code ou crée des tâches kanban.
5. La réponse revient dans le salon, et les faits durables sont écrits dans un skill ou dans la mémoire.

## Flux type : un job planifié

1. Le scheduler lance un script (ex. rappel quotidien).
2. Le script lit un fichier local, décide s'il y a quelque chose à dire, puis écrit sur stdout.
3. La sortie est envoyée au salon. **Aucun appel de modèle, donc aucun coût.**
4. En cas d'échec, une alerte est émise et le job reste actif.

## Accès et réseau

- Tout passe par un réseau privé (Tailscale). SSH n'est pas exposé publiquement.
- Les sites publics éventuels sortent par un tunnel (Cloudflare Tunnel) vers un port local, sans ouvrir de port sur la box.
- Le serveur n'est pas un point unique de confiance : les sauvegardes sont poussées aussi vers l'extérieur.

## Machines de calcul ponctuelles

Pour les entraînements ou benchmarks GPU, j'utilise un PC dédié ou un pod cloud à la demande. L'agent les pilote en SSH, mais **le lancement reste soumis à mon accord**, sauf pour des boucles nocturnes explicitement autorisées.
