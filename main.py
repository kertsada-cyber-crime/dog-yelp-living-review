import os

# Candidates considered (rated against: Yelp voice, fresh observation,
# dog logic, one specific household, punchline not saved for the end):
# 1. Door-waiting / smells of another dog, called it "work" - strong but stock.
# 2. Pills hidden in peanut butter, apologises to a chair - sweet, diffuse.
# 3. Expensive dog bed, owner sleeps diagonally across it - good, two beats.
# 4. Sings to the showerhead, ignores howling backup - fresh, weaker return.
# 5. Folds my blanket then sits on it "to warm it up" - cosy, low stakes.
# 6. One Sunday meatball called an accident = rent; pedal trash - winner:
#    a named ritual, dog economics, rating up front, second joke to close.
ENTRY = (
    "★★★★☆ Chef Dan drops exactly one meatball every Sunday and calls it "
    "an accident; I call it rent. Minus one star: the good trash now hides "
    "behind a pedal I still respect."
)


def main():
    # Gate: exactly one line, 1-199 characters, no trailing newline.
    assert 1 <= len(ENTRY) <= 199
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
