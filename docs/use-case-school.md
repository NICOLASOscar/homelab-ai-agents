# Cas d'usage : mes études

L'agent me sert d'assistant de scolarité. Il récupère les supports et le planning, suit les devoirs, me demande ce que j'ai vu en cours et construit un plan de révisions. Presque tout tourne en **jobs sans LLM** ; le modèle n'intervient que quand je réponds.

```mermaid
flowchart TB
  subgraph Sources
    LMS[Plateforme de cours - Moodle]
    PLAN[Planning de l'école - export .ics]
    MAN[Ajouts manuels - devoirs.md]
  end
  subgraph Jobs["Jobs planifiés (sans LLM)"]
    S1[Synchro des supports - toutes les 2 h]
    S2[Synchro du planning - toutes les 4 h]
    S3[Scan des devoirs - quotidien]
    S4[Rappels révisions - toutes les 15 min]
  end
  subgraph Données
    V[(Coffre de notes Markdown - versionné git)]
    DB[(Fichiers d'état : matières, plan, devoirs)]
  end
  CAL[Agendas : Cours / Devoirs / Révisions]
  DC[Salons Discord dédiés]
  AG[Agent + skill planificateur]

  LMS --> S1 --> V
  PLAN --> S2 --> CAL
  LMS --> S3
  MAN --> S3 --> DC
  S3 --> CAL
  S2 --> S4
  DB --> S4 --> DC
  DC -- ma réponse --> AG --> DB
```

## Ce qui tourne

| Job | Fréquence | Ce qu'il fait |
|---|---|---|
| Synchro des supports | 2 h | Télécharge les nouveaux fichiers de cours via l'API web de Moodle, rangés par matière dans mon coffre de notes |
| Synchro du planning | 4 h | Récupère l'emploi du temps (.ics) et le reflète dans un agenda « Cours » |
| Devoirs | quotidien + 30 min | Fusionne les devoirs de la plateforme et mes ajouts manuels, poste un récap et tient à jour un agenda « Devoirs » |
| Révisions | 15 min | Rappel du matin, question de fin de journée, planning de la semaine le dimanche |

Tous ces jobs sont **silencieux quand il n'y a rien à dire** et ne parlent que pour signaler une nouveauté ou une erreur.

## La boucle de fin de journée

1. Le job voit, d'après le planning, que mon dernier cours est fini.
2. Il me demande dans un salon dédié ce qu'on a vu, et prépare le contexte (cours du jour) dans un fichier d'état.
3. Je réponds en langage naturel : « en signal on a fait la TF, j'ai pas compris le fenêtrage ».
4. L'agent charge le skill de planification et :
   - met à jour une fiche par matière (où j'en suis, points faibles, échéances, journal) ;
   - planifie des révisions espacées : rappel rapide à J+1, exercices à J+3, révision à J+7, puis préparation d'examen ;
   - rapproche les points faibles et adapte la charge aux jours chargés.
5. Le lendemain matin, le job place les révisions dans les créneaux libres et me poste l'emploi du temps du jour.

## La « base » de cours

Pas de vraie base de données : des **fichiers texte lisibles et versionnés**, que l'agent et moi éditons tous les deux.

- `matieres/<matière>.md` : où j'en suis, points faibles, échéances, journal daté
- `plan.md` : révisions par jour (`## AAAA-MM-JJ` puis cases à cocher)
- `devoirs.md` : `- [ ] AAAA-MM-JJ | Matière | Intitulé`
- un fichier d'état JSON pour l'échange entre le job et l'agent
- les supports de cours dans un coffre de notes Markdown synchronisé par git entre le serveur et mon PC

Avantage : je peux tout corriger à la main, tout est diffable, et l'agent n'a pas besoin d'outil spécial.

## Choix techniques

- **Synchro idempotente vers l'agenda** : chaque événement porte une clé stable (hash source + matière + intitulé) dans ses métadonnées privées. Le script crée, met à jour ou supprime, sans doublon.
- **Ne jamais toucher ce qu'on n'a pas créé** : seuls les événements marqués par le script peuvent être modifiés ou supprimés.
- **Les API ne disent pas tout** : certains devoirs n'apparaissent pas dans le calendrier de la plateforme. Un scan complet quotidien compare avec l'état connu et ne signale que les nouveautés.
- **Annulations** : un cours annulé mais encore présent dans le planning passe par une liste d'exceptions appliquée partout.
- **`--dry-run` et `--now`** sur chaque script, pour tester un scénario (« dimanche 19 h ») sans rien envoyer.

Exemple simplifié : [`examples/scripts/calendar_sync_key.py`](../examples/scripts/calendar_sync_key.py).
