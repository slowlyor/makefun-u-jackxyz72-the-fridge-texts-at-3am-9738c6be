"""Write one 3am text message from a fridge to its owner.

The winning shape, per the brief: unmistakably a fridge texting at 3am,
a real laugh, a recognisable late-night kitchen habit, a fresh angle,
and no explaining the joke. Candidates are scored on those axes and the
best one is written out, deterministically.
"""

# Each candidate is a text the fridge might send. The voice is dry,
# slightly needy, and observant about what happens after midnight.
CANDIDATES = [
    "u up? 3am. you just ate shredded cheese by the handful in my light "
    "like a raccoon with a mortgage. no judgment. some judgment.",
    "3:07am. third visit tonight. still no new food in me. "
    "i am a fridge, not a slot machine.",
    "hey. it's 3am. you opened me, stared for a full minute, and left. "
    "i contain food, not answers.",
    "u up? the pickles are. you've opened me four times tonight and "
    "taken nothing. i'm starting to feel decorative.",
    "3am. the leftover rice has seen things. mostly you, in the dark, "
    "eating it cold over the sink. we don't talk about it.",
]


def score(line):
    """Reward the brief's criteria; penalise length and explanation."""
    text = line.lower()
    points = 0
    # Criterion 1: clearly a fridge texting its owner at 3am.
    if "3am" in text or "3:" in text:
        points += 4
    if text.startswith("u up?") or text.startswith("hey"):
        points += 3  # texting register, not a caption
    if " my light" in text or "opened me" in text or "in me" in text:
        points += 3  # first-person appliance, watching
    # Criterion 2/3: a concrete, recognisable late-night habit.
    for habit in ("shredded cheese", "handful", "stared", "cold",
                  "over the sink", "third visit", "four times"):
        if habit in text:
            points += 2
    # Criterion 4: a fresh, surprising image rather than the obvious one.
    for image in ("raccoon with a mortgage", "slot machine",
                  "feel decorative", "not answers"):
        if image in text:
            points += 3
    # Criterion 5: tight. Every character past a text-message breath
    # costs a little, and a line over the gate limit is worthless.
    if len(line) > 160:
        return -1000
    points -= max(0, len(line) - 110) // 10
    return points


def choose():
    """Pick the highest-scoring candidate; ties keep the earlier line."""
    best = None
    best_score = None
    for line in CANDIDATES:
        value = score(line)
        if best_score is None or value > best_score:
            best, best_score = line, value
    return best


def main():
    import os

    line = choose()
    # The gate: UTF-8 text, 1 to 160 characters, not only whitespace.
    assert 1 <= len(line) <= 160, len(line)
    assert line.strip(), "entry must not be blank"
    line.encode("utf-8")  # raises if it somehow is not encodable

    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
    except OSError:
        # Local runs may not be able to create /output; fall back to a
        # sibling output folder so the entry can still be inspected.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w",
                  encoding="utf-8") as handle:
            handle.write(line + "\n")


if __name__ == "__main__":
    main()
