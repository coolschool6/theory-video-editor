"""Find named listening references for a theory edit. Python 3, standard library."""
import argparse
import csv
from pathlib import Path
import sys

MOMENTS = {
    "quote": ["Evading Questions", "Interrogation", "Searching", "Watching and Planning"],
    "discovery": ["The Rip", "Phantom Resurrectionem", "The Leviathan", "The Unknown"],
    "callback": ["I Tremble", "Hallucinations", "Dischord", "Particle Emission"],
    "contradiction": ["Solids", "Do You Trust Me?", "Impossible Theory"],
    "pattern": ["Particle Emission", "Across The World", "Electric Spark"],
    "comedy": ["Light-Footed", "I Tremble", "Twelfth Street Rag", "Catch up Later"],
    "dread": ["Skull Rock", "Shadow Creeping", "Black Shadow", "Catacombs"],
    "reversal": ["Ulterior Motive", "Rig the Game", "Sense of Betrayal"],
    "aftermath": ["End of Rain", "Empty", "A Moment of Clarity"],
    "investigation": ["Searching for Monsters", "Police Driving", "After Hours", "Submarine Exploration"],
}

REFS = Path(__file__).resolve().parents[1] / "references"


def load_edits():
    edits = {}
    for line in (REFS / "suspense.md").read_text(encoding="utf-8-sig").splitlines():
        if not line.startswith("|"):
            continue
        cells = [x.strip() for x in line.strip("|").split("|")]
        if len(cells) != 5 or cells[0] in ("Edit key", "---"):
            continue
        key, technique, direction, music, effects = cells
        if key in edits:
            raise ValueError(f"Duplicate edit key {key}")
        edits[key] = (technique, direction, music.split(" → "), effects)
    return edits


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    edits = load_edits()
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--list-edits", action="store_true", help="List advanced suspense edits")
    mode.add_argument("--edit", choices=edits, help="Show directions, sound ideas and music in sequence")
    mode.add_argument("--moment", choices=sorted(MOMENTS))
    parser.add_argument("--search", default="", help="Filter by track, artist, creator, film or evidence type")
    parser.add_argument("--repeat", action="store_true", help="Only tracks indexed more than once")
    args = parser.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if args.list_edits:
        for key, (name, _, _, _) in edits.items():
            print(f"{key}  {name}")
        return
    path = REFS / "music.csv"
    with path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.reader(handle)
        next(reader)
        rows = list(reader)
    order = MOMENTS.get(args.moment)
    if args.edit:
        name, direction, order, effects = edits[args.edit]
        print(name, direction, "Sound ideas — " + effects, sep="\n")
        print("Audition order — " + " → ".join(order))
    if order:
        absent = set(order) - {r[3] for r in rows}
        if absent:
            parser.error("Missing tracks " + repr(absent))
        rows = sorted([row for row in rows if row[3] in order], key=lambda r: order.index(r[3]))
    titles = [r[3] for r in rows]
    for row in rows:
        creator, film, time, track, artist, evidence, url = row
        if args.repeat and titles.count(track) < 2:
            continue
        if args.search.casefold() in " ".join(row[:-1]).casefold():
            print(f"{track} — {artist} | {creator} · {film} {time} | {evidence} | {url}")
if __name__ == "__main__":
    main()
