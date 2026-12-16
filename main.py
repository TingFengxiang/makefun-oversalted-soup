"""Write the entry text to /output/entry.txt for the judge."""
import os

ENTRY = '1. Take the pot off the heat; do not add sugar or bread.\n2. Stir in 500 ml hot water and 1 tsp lemon juice or vinegar; taste.\n3. Add 2 peeled, quartered potatoes and simmer 10 minutes, then remove them; they carry out salty broth.\n4. If still salty, stir in 200 g unsalted cooked rice or pasta, or 150 ml plain yogurt/cream for a creamy soup.\n5. Finish with fresh herbs and a drizzle of oil; serve smaller bowls with unsalted bread.\nWhy it works: dilution and unsalted bulk lower salt in every spoonful; acid and fat make the remaining salt taste balanced.'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
