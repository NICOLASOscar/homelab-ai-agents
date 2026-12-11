# Sécurité et ce que je garde privé

## Ce qui n'est jamais dans un repo

- Clés d'API, tokens, cookies, fichiers `.env`
- Identifiants de serveurs Discord, de salons, d'utilisateurs
- Noms de machines, adresses IP, domaines internes
- Données personnelles (cours, notes, finances, santé)
- Bases de données issues de sources tierces

## Pratiques

- **Secrets** dans des fichiers hors du dépôt, avec droits `600`, et un `.gitignore` qui couvre aussi les sauvegardes du type `.env.*`.
- **Réseau** : accès par VPN maillé, pas de SSH public, tunnel sortant pour les sites publics.
- **Garde-fous pour agents** : hooks qui refusent les commandes dangereuses (copie de base de prod, écriture sur le serveur depuis un poste de dev, suppression récursive).
- **Approbations** : les commandes sensibles demandent une validation, avec une liste d'autorisations explicite.
- **Moindre privilège** : des jetons séparés par usage, en lecture seule quand c'est possible.
- **Avant de publier un repo** : scan de secrets sur tout l'historique, relecture manuelle, et si besoin nouveau dépôt avec un historique propre.
- **Cadre légal** : aucun traitement ou démarchage de données personnelles avant validation RGPD.

## Limites assumées

C'est une infrastructure personnelle, pas un système de production d'entreprise. Pas de haute disponibilité, un seul serveur, une supervision légère.
