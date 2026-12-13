import os

TEXT = """Paris at Dawn — Coco Mademoiselle-inspired perfume (30 ml)
Mix in 10 minutes. Need: 30 ml glass spray bottle, funnel, 25 ml perfumer's alcohol (or 190-proof vodka), oils below (~$7 with a starter set).
1. Base first, into empty bottle: 8 drops white musk, 6 vanilla, 6 patchouli, 3 vetiver.
2. Heart: 10 drops May rose (or rose), 8 jasmine, 6 lychee fragrance oil.
3. Top: 12 drops Sicilian/sweet orange, 10 bergamot (FCF, sun-safe).
Twist: 2 extra lychee drops over the citrus — orange sparkles like fresh fruit, not candy.
4. Add alcohol, cap, roll 1 minute. Rest dark 48 hours, shaking daily; wear then (deepens over 2 weeks).
~12% eau de parfum. Patch-test inner arm; avoid broken skin. Bright citrus, rosy-jasmine heart, warm patchouli-musk drydown — clean, elegant, Coco in spirit."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
