---
name: sync-calendrier
description: Use when synchronizing assignments to a calendar. Idempotent, no duplicates.
---

# Synchro calendrier

## Quand l'utiliser
Quand je demande d'ajouter ou de mettre à jour des échéances dans mon calendrier.

## Procédure
1. Lire la liste source (fichier local).
2. Pour chaque élément, calculer une clé stable (titre + date).
3. Chercher la clé dans le calendrier ; créer seulement si elle est absente.
4. Écrire un résumé : créés / déjà présents / ignorés.

## Pièges
- Les dates sont en heure locale ; ne jamais convertir en UTC implicitement.
- Ne jamais supprimer un événement qu'on n'a pas créé.
- En cas d'erreur d'API, ne rien écrire à moitié : annuler et signaler.
