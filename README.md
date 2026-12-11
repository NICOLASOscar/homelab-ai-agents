# homelab-ai-agents

Comment je travaille avec des agents IA au quotidien : un petit serveur Linux qui tourne 24/7, un agent principal ([Hermes](https://hermes-agent.nousresearch.com)), des agents de code en CLI, et une règle de base : **zéro dépense inutile**.

> Ce repo décrit une **architecture et des pratiques**, avec des exemples génériques. Il ne contient aucune config réelle, aucun identifiant, aucune donnée personnelle.

## En une image

```mermaid
flowchart LR
  subgraph Clients
    D[Discord / Telegram]
    DESK[App desktop]
    PC[PC / Mac via Tailscale]
  end
  subgraph Serveur["Serveur maison (Linux, 8 coeurs, 14 Go)"]
    GW[Gateway agent]
    CRON[Scheduler : jobs no-agent + jobs LLM]
    SK[(Skills = mémoire procédurale)]
    MEM[(Mémoire courte + sessions)]
    KB[Kanban : tâches déléguées]
    SVC[Services perso : bots, dashboards, apps]
  end
  subgraph Modèles
    MAIN[Modèle principal - abonnement]
    FREE[Modèles gratuits - NIM / OpenRouter :free]
    CLI[CLIs de code : Claude Code, Antigravity, Vibe, T3 Code]
  end
  D --> GW
  DESK --> GW
  PC -. Tailscale .-> Serveur
  GW --> MAIN
  GW --> FREE
  GW --> CLI
  CRON --> GW
  GW <--> SK
  GW <--> MEM
  GW --> KB
```

## Ce que contient le repo

| Dossier | Contenu |
|---|---|
| [`docs/architecture.md`](docs/architecture.md) | Les briques et pourquoi elles sont là |
| [`docs/model-routing.md`](docs/model-routing.md) | Quel modèle pour quelle tâche, et comment je garde le coût à zéro |
| [`docs/skills-and-memory.md`](docs/skills-and-memory.md) | Skills, mémoire, et ce que je mets où |
| [`docs/automation.md`](docs/automation.md) | Crons, jobs sans LLM, idempotence, verrous |
| [`docs/security.md`](docs/security.md) | Ce que je garde privé, secrets, réseau, garde-fous |
| [`docs/lessons-learned.md`](docs/lessons-learned.md) | Ce qui a cassé et ce que j'en ai tiré |
| [`docs/use-case-school.md`](docs/use-case-school.md) | Cas d'usage : supports, planning, devoirs et plan de révisions automatisés |
| [`docs/dev-workflow.md`](docs/dev-workflow.md) | Ma stack de dev : agents de code, worktrees, vérification, revue, déploiement |
| [`examples/`](examples) | Exemples génériques : unit systemd, cron, script no-agent, skill, config |

## Ce que j'en fais au quotidien

- **Études** : supports de cours et planning synchronisés, devoirs suivis, question de fin de journée et plan de révisions espacées. [Détails](docs/use-case-school.md)
- **Développement** : je pilote des agents de code, avec tests, revue et déploiement par `git push`. [Détails](docs/dev-workflow.md)
- **Veille et bots** : veille IA automatisée, bots communautaires, rappels par sujet.

## Principes

1. **Le LLM seulement quand il faut.** Un rappel quotidien ou une synchro est un script déterministe, pas un appel de modèle.
2. **Routage par coût.** Le modèle cher est réservé à ce qui demande du raisonnement. Le reste passe sur des modèles gratuits.
3. **Les procédures vivent dans des skills**, pas dans la mémoire. La mémoire reste petite et ne contient que ce qui s'applique à toutes les sessions.
4. **Tout ce qui tourne seul est vérifiable** : logs, verrous, sauvegardes, alertes en cas d'échec.
5. **Accès distant uniquement via un réseau privé** (Tailscale). Aucun service d'administration exposé sur Internet.
6. **Vérifier avant de dire "terminé"** : tests, build, démarrage réel.

## Stack

- **OS / matériel** : Ubuntu sur un petit PC (8 coeurs, 14 Go de RAM), accessible en SSH via Tailscale
- **Agent principal** : Hermes (gateway, scheduler, skills, kanban, délégation à des sous-agents)
- **Agents de code** : Claude Code, Antigravity, Mistral Vibe, T3 Code (interface web pour piloter ces CLIs)
- **Interfaces** : Discord (un salon par sujet), app desktop, Telegram pour les notifications
- **Services** : unités systemd en mode utilisateur, `flock` pour éviter les exécutions concurrentes, sauvegardes quotidiennes

## Pourquoi ce repo

Je voulais documenter une façon de travailler plutôt qu'un produit : comment on rend des agents utiles sur la durée (mémoire, automatisation, routage, sécurité), en solo et avec un budget nul.

## Licence

MIT, voir [LICENSE](LICENSE).
