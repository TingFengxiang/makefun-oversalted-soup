"""Entry program: writes the judged text to /output/entry.txt.

The text is assembled line by line so each line can be reviewed
on its own; the written bytes are unchanged from the first version.
"""
from pathlib import Path

LINES = ['1. Take the pot off the heat; do not add sugar or bread.', '2. Stir in 500 ml hot water and 1 tsp lemon juice or vinegar; taste.', '3. Add 2 peeled, quartered potatoes and simmer 10 minutes, then remove them; they carry out salty broth.', '4. If still salty, stir in 200 g unsalted cooked rice or pasta, or 150 ml plain yogurt/cream for a creamy soup.', '5. Finish with fresh herbs and a drizzle of oil; serve smaller bowls with unsalted bread.', 'Why it works: dilution and unsalted bulk lower salt in every spoonful; acid and fat make the remaining salt taste balanced.']


def entry_text():
    return "\n".join(LINES) + "\n"


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
