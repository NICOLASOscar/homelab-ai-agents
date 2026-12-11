# Skills et mémoire

## Deux niveaux

| | Mémoire | Skills |
|---|---|---|
| Chargé | À chaque tour | Seulement quand pertinent |
| Taille | Quelques centaines de mots | Illimitée (avec fichiers annexes) |
| Contenu | Qui je suis, environnement, conventions globales | Procédures, pièges, préférences propres à une tâche |

Règle : **si ça ne s'applique pas à toutes les sessions, ça va dans un skill.**

## Anatomie d'un skill

```
mon-skill/
  SKILL.md        # quand l'utiliser + procédure
  references/     # détails (API, schémas)
  scripts/        # outils réutilisables
```

La description du skill commence par "Use when ..." pour que l'agent sache quand le charger. Voir [`examples/skill/SKILL.md`](../examples/skill/SKILL.md).

## Cycle d'amélioration

1. Je fais une tâche difficile avec l'agent.
2. Si on a découvert un piège ou une meilleure méthode, l'agent **corrige le skill** (pas la mémoire).
3. Au prochain usage, la procédure est déjà bonne.

## Ce que j'y mets

- Procédures de sync (cours, calendrier, sauvegardes)
- Conventions de projets de code
- Workflows de revue
- Règles de routage de modèles
- Pièges de plateformes (contournements de blocages, limites d'API)
