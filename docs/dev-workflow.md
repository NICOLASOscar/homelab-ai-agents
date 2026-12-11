# Ma stack de dev

Je code surtout **en pilotant des agents**, avec des garde-fous pour que le résultat soit vérifié et non simplement plausible.

```mermaid
flowchart LR
  ME[Moi : Discord / desktop / navigateur] --> H[Agent principal]
  ME --> T3[T3 Code : interface web des CLIs]
  H -->|délègue| CC[Claude Code]
  H -->|délègue| AG[Antigravity]
  H -->|délègue| VB[Mistral Vibe]
  T3 --> CC
  H -->|découpe| KB[Kanban : workers + revue]
  CC & AG & VB --> WT[Worktree git par tâche]
  WT --> TEST[Tests / build / démarrage]
  TEST --> REV[Revue par un 2e modèle]
  REV --> GIT[Push : GitHub ou dépôt de déploiement]
  GIT --> PROD[Service systemd + tunnel]
```

## Les outils

| Outil | Usage |
|---|---|
| **Agent principal** | Chef d'orchestre : comprend la demande, explore, délègue, vérifie, rend compte |
| **Claude Code** | Gros développements, refactors, en tâche de fond avec effort élevé |
| **Antigravity** (Gemini) | Second avis, tâches parallèles |
| **Mistral Vibe** | Alternative via son CLI |
| **T3 Code** | Interface web auto-hébergée pour suivre et reprendre les sessions des CLIs depuis n'importe quel appareil |
| **Kanban** | Gros chantiers découpés en tâches assignées à des workers, avec une étape de revue |
| **Sous-agents** | Recherche, résumé, lecture de gros fichiers, sans polluer le contexte principal |

## Le déroulé type

1. **Cadrage** : je décris le besoin ; l'agent lit le code et les docs du projet (un fichier de contexte par repo : conventions, commandes, pièges).
2. **Délégation** : la tâche part vers un CLI de code dans un worktree dédié, pour que plusieurs chantiers avancent sans se marcher dessus.
3. **Vérification obligatoire** : tests, build, démarrage réel du service. Pas de « c'est fait » sans sortie d'exécution.
4. **Revue** : un second modèle relit le diff (sécurité, bugs, cohérence) avant commit.
5. **Déploiement** : `git push` vers un dépôt nu sur le serveur, dont le hook redéploie le service.
6. **Mémoire** : les pièges découverts vont dans le skill du projet.

## Méthodes que j'impose aux agents

- **TDD** quand c'est pertinent : test rouge, puis vert, puis refactor.
- **Débogage systématique** : reproduire et comprendre la cause avant de corriger.
- **Hooks de protection** : refus automatique des commandes qui toucheraient la prod depuis le poste de dev (copie de base, rsync vers le serveur).
- **Documentation de décisions** dans le repo, pas seulement dans le fil de discussion.

## Infra derrière

- Services en **unités systemd utilisateur**, redémarrage automatique.
- Sites publics derrière un **tunnel sortant**, administration via **réseau privé** uniquement.
- Autres machines (PC, Mac, GPU) pilotées en SSH pour les tests multi-OS ou le calcul ; les campagnes GPU se lancent avec mon accord.
- Pods GPU cloud à la demande pour les entraînements ponctuels, éteints après usage.
