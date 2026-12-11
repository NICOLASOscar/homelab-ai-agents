# Routage des modèles

Objectif : **ne payer que l'abonnement déjà en place** et utiliser des offres gratuites pour tout le reste.

## Les niveaux

| Niveau | Usage | Exemple |
|---|---|---|
| **Principal** | Conversation avec moi, décisions, code délicat | Modèle de l'abonnement |
| **Par défaut gratuit** | Tâches courantes, résumés, recherche | Modèle gratuit chez un fournisseur d'inférence (tier gratuit) |
| **Secours** | Si le défaut est en panne ou limité | Autre modèle `:free`, puis un second fournisseur gratuit |
| **Sous-agents** | Travail isolé, parallèle, peu critique | Modèle gratuit |
| **Compression de contexte** | Résumer les vieux échanges | Modèle gratuit (qualité suffisante, coût nul) |
| **CLIs de code** | Gros chantiers de développement | Claude Code, Antigravity, Vibe |

## Règles

1. **Décider par la tâche, pas par habitude.** Si un script suffit, pas de LLM.
2. **Un modèle fort ne fait pas du tri ou du résumé.**
3. **Chaîne de secours explicite.** Une panne ou un quota ne doit pas bloquer l'ensemble.
4. **Surveiller les quotas** avant les longues tâches, et demander plutôt que dégrader en silence.

## Réduire les tokens

- Compression de contexte déclenchée tôt (~64k) avec un modèle gratuit.
- Jeux d'outils réduits par plateforme : pas d'outils d'image ni de contrôle du bureau sur Discord.
- Sessions compactées après inactivité, remises à zéro après quelques heures.
- Mémoire minuscule, procédures dans des skills chargés à la demande.
- Cache de prompt activé.

## Agents de code

Je délègue le gros développement à un CLI de code avec un niveau d'effort élevé, en tâche de fond, avec une règle simple : **tests, build et démarrage réel avant de dire que c'est fini.** Pour les revues, un second modèle relit avant commit.
