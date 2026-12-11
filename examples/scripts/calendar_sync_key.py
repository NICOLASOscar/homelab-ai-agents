#!/usr/bin/env python3
"""Synchro idempotente d'une liste d'échéances vers un agenda (exemple simplifié).

Principe : chaque élément reçoit une clé stable, stockée dans les métadonnées privées
de l'événement. On ne crée que ce qui manque, on met à jour ce qui a changé, et on ne
supprime que des événements créés par ce script.

`Calendar` est une interface abstraite : brancher ici Google Calendar, CalDAV, etc.
"""
import hashlib
from dataclasses import dataclass
from datetime import date

KEY = "sync_key"


@dataclass(frozen=True)
class Item:
    due: date
    subject: str
    title: str
    done: bool = False

    @property
    def key(self) -> str:
        return hashlib.sha1(f"{self.subject}|{self.title}".encode()).hexdigest()[:16]


def parse(lines):
    """`- [ ] 2026-12-18 | Matière | Intitulé`"""
    for line in lines:
        if not line.startswith(("- [ ] ", "- [x] ")):
            continue
        d, subject, title = (p.strip() for p in line[6:].split("|", 2))
        yield Item(date.fromisoformat(d), subject, title, done=line.startswith("- [x]"))


def plan(items, existing):
    """existing : {clé: événement} des événements créés par ce script uniquement."""
    wanted = {i.key: i for i in items if not i.done}
    actions = []
    for k, item in wanted.items():
        ev = existing.get(k)
        if ev is None:
            actions.append(("create", item))
        elif ev["date"] != item.due.isoformat():
            actions.append(("update", item))
    for k in existing.keys() - wanted.keys():
        actions.append(("delete", k))
    return actions


if __name__ == "__main__":
    src = ["- [ ] 2026-12-18 | Signal | TP filtrage", "- [x] 2026-12-10 | Réseaux | Compte rendu"]
    existing = {Item(date(2026, 12, 10), "Réseaux", "Compte rendu").key: {"date": "2026-12-10"}}
    for a in plan(list(parse(src)), existing):
        print(a)
