#!/usr/bin/env python3
"""Job no-agent : lit une liste de tâches et écrit un rappel sur stdout.

Aucun appel LLM. Si rien à dire, ne rien écrire (silence).
Format du fichier : une tâche par ligne, "- [ ] texte" ou "- [x] texte".
"""
import sys
from pathlib import Path

TODO = Path.home() / "todo" / "projets.md"


def main() -> int:
    if not TODO.exists():
        return 0
    open_items = [l[6:].strip() for l in TODO.read_text(encoding="utf-8").splitlines()
                  if l.startswith("- [ ] ")]
    if not open_items:
        return 0
    print(f"**Rappel** : {len(open_items)} tâche(s) ouverte(s)")
    for item in open_items[:10]:
        print(f"- {item}")
    if len(open_items) > 10:
        print(f"... et {len(open_items) - 10} autre(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
