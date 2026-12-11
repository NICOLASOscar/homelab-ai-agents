# Automatisation

## Deux types de jobs

**No-agent** : un script lit, calcule, affiche. La sortie est livrée telle quelle. Coût zéro, comportement déterministe.
Exemples : rappels quotidiens, synchronisation de calendrier, veille RSS, statistiques d'usage.

**Agent** : le LLM raisonne (résumer, trier, rédiger). À réserver aux cas qui le justifient.

## Bonnes pratiques

- **`flock`** sur chaque job qui peut chevaucher le suivant.
- **Idempotence** : relancer un job ne doit pas créer de doublons (clé d'idempotence, état local).
- **Sorties vides = silence.** Un job qui n'a rien à dire n'écrit rien.
- **Fuseau explicite.** Les heures de cron sont en heure locale, et c'est écrit dans la doc.
- **Récupération sur échec** : le dernier échec est visible, le job continue.
- **Journaux** par job, rotation, et un état lisible (JSON) pour les tableaux de bord.

## Sauvegardes

- Quotidiennes, nocturnes, avec un décalage entre les jobs pour éviter les pics.
- Copie hors serveur, pas seulement locale.
- Les bases de données volumineuses sont exclues de git et sauvegardées à part.
- Je teste la restauration de temps en temps.

## Exemples

- [`examples/cron/crontab.example`](../examples/cron/crontab.example)
- [`examples/scripts/daily_reminder.py`](../examples/scripts/daily_reminder.py)
- [`examples/systemd/my-bot.service`](../examples/systemd/my-bot.service)
