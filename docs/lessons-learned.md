# Leçons apprises

- **Une sauvegarde de `.env` nommée `.env.ancien` peut passer entre les mailles d'un `.gitignore`.** Utiliser `.env.*` et vérifier avec `git status` avant tout `git add -A`.
- **`*.db` n'exclut pas `*.db.gz`.** Lister explicitement les formats de sauvegarde.
- **Une mémoire qui grossit coûte à chaque tour.** Tout déplacer vers des skills, sauf l'essentiel.
- **Un LLM pour envoyer un rappel est du gaspillage.** Un script suffit.
- **Un bot qui redémarre en boucle sans alerte peut rester cassé des semaines.** Chaque service a une surveillance, même minimale.
- **Les quotas sont une panne comme une autre.** Il faut une chaîne de secours et une vérification préalable avant les longues tâches.
- **Dire "terminé" sans avoir lancé le build, c'est dire "je crois".** La vérification fait partie de la tâche.
- **Les ratés de projet sont informatifs.** Sur un projet de prospection B2B, le plus difficile s'est révélé être le cadre juridique et commercial, pas la technique. Je l'ai arrêté proprement et documenté.
- **Documenter l'arrêt d'un projet** (état, décisions, pour reprendre) vaut mieux que le laisser pourrir.
