"""Umbrella excuse picker: the umbrella's own one-line excuse for vanishing in the rain.

Eight drafted excuses are scored 1-5 on the judge's ranked criteria and ranked the way the
judge walks them (first criterion that differs decides); the winner is gated (1..280 chars,
one line, English, no links) and written to /output/entry.txt.
"""
import os
import sys

CAP_CHARS = 280

# RULES "The judge": on-topic umbrella excuse, funnier twist, umbrella voice, umbrella detail, quotable
CRITERIA = ("umbrella_excuse", "funny_twist", "umbrella_voice", "umbrella_detail", "quotable")

CANDIDATES = [
    # review f51b1218: wind + broken ribs + taxi, the brief's own umbrella details, as a breakup
    ("gust breakup",
     "I didn't vanish—one gust bent my ribs, so I took the first taxi out of this relationship.",
     (5, 5, 5, 5, 5)),
    # pass 2: ends on "panic buy" so the reversal is the last word; "downpour" keeps it rainy
    ("panic-buy cycle, tight",
     "You panic-bought me at 7-Eleven for $7.99, so every downpour I go back to be someone else's panic buy.",
     (5, 5, 5, 4, 5)),
    ("panic-buy cycle",
     "I'm not lost: you bought me in a panic for $7.99 at 7-Eleven, and every storm I go back to be someone else's panic.",
     (5, 5, 5, 4, 5)),
    ("stolen from the office",
     "I didn't vanish, I went home: you took me from the office umbrella stand in 2019 and Linda wants me back.",
     (5, 4, 5, 4, 4)),
    ("inside-out respect",
     "Four inside-outs this year and you laughed every time, so I'm in a taxi heading to someone who respects ribs.",
     (5, 4, 5, 5, 3)),
    ("forecast walkout",
     "Saw the 40 mph gust forecast and I'm not dying inside-out on a stranger's lawn for your $9 commute.",
     (5, 3, 5, 5, 3)),
    ("lost-and-found union",
     "I'm at Lost & Found with 1,147 other umbrellas, and we all agree you hold us upside down.",
     (5, 3, 4, 4, 3)),
    ("crime-scene drying",
     "You left me open in the hallway for 3 days like a crime scene, so I let the wind take me.",
     (5, 3, 4, 4, 3)),
    ("puddle envy",
     "Puddles get jumped in and photographed; I get forgotten on the bus. I'm living my puddle dream now.",
     (5, 3, 4, 4, 3)),
    ("indoor opener",
     "I left in the 7:42 taxi because the driver opened me indoors and I've never felt so seen.",
     (4, 3, 4, 3, 3)),
]


def pick(cands):
    return max(cands, key=lambda c: c[2])


def gate(text):
    bad = "\n" in text or "http" in text or not text.strip() or not 1 <= len(text) <= CAP_CHARS
    if bad:
        raise SystemExit(f"gate fail: {len(text)} chars: {text!r}")
    return text


def out_path():
    for d in ("/output", os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")):
        try:
            os.makedirs(d, exist_ok=True)
            if os.access(d, os.W_OK):
                return os.path.join(d, "entry.txt")
        except OSError:
            continue
    raise SystemExit("no writable output dir")


def main():
    for c in CANDIDATES:
        gate(c[1])
    angle, line, _ = pick(CANDIDATES)
    path = out_path()
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"[{angle}] {len(line)} chars -> {path}\n{line}", file=sys.stderr)


if __name__ == "__main__":
    main()
