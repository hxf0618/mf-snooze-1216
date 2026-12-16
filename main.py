"""Funniest one-line excuse for hitting snooze.

Eight candidates, hand-scored 1-5 on scene / voice / twist.
Winner = highest total; ties go to the shorter line. Cap: 120 chars.
"""

CANDIDATES = [
    # scene 5: the nine minutes are exact and universal. voice 5: deadpan
    # diplomat reporting back. twist 5: reframes surrender as a victory
    # over consciousness itself.
    # Revision after running v1: "terms were generous" gives the
    # negotiation a punchline instead of ending on the claim of winning.
    {"text": "I wasn't ignoring the alarm; I negotiated a nine-minute ceasefire with consciousness. The terms were generous.",
     "scene": 5, "voice": 5, "twist": 5},
    {"text": "My alarm said rise and shine. I chose neither, but with total conviction.",
     "scene": 3, "voice": 4, "twist": 4},
    {"text": "Nine more minutes is not laziness. It's a limited-edition morning.",
     "scene": 3, "voice": 3, "twist": 4},
    {"text": "I hit snooze because my dreams were in the middle of a season finale.",
     "scene": 4, "voice": 3, "twist": 4},
    {"text": "The bed made a counteroffer and, frankly, it negotiated better than my boss.",
     "scene": 4, "voice": 4, "twist": 3},
    {"text": "I needed nine minutes to transition from corpse to employee.",
     "scene": 4, "voice": 3, "twist": 4},
    {"text": "Snoozing is just me speed-running regret in nine-minute intervals.",
     "scene": 3, "voice": 4, "twist": 4},
    {"text": "My future self can handle it. He has nine minutes more experience.",
     "scene": 3, "voice": 4, "twist": 4},
]


def pick_winner(candidates):
    return max(
        candidates,
        key=lambda c: (c["scene"] + c["voice"] + c["twist"], -len(c["text"])),
    )["text"]


def main():
    line = pick_winner(CANDIDATES)
    assert len(line) <= 120, f"over cap: {len(line)} chars"
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(line + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
