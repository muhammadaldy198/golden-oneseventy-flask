# SPDX-License-Identifier: MIT
import os

# Golden One-Seventy Decigram: 170g, 30.6g fragrance + 139.4g alcohol.
# Vanilla heaviest 5.1g, bergamot smallest 0.3g. Checkpoints 12.0/25.3/30.6.
RECIPE = (
    "Golden One-Seventy Decigram, a J'adore-inspired perfume for "
    "one 170g bottle, cosmetic-grade oils only, never food "
    "extracts. Weigh on a 0.1g scale into 139.4g perfumer's "
    "alcohol, base first: vanilla 5.1g, musk 3.4g, cedar 2.1g, "
    "blackberry 1.4g; scale checkpoint 12.0g, reweigh if it "
    "misses. Heart next: jasmine 3.7g, rose 3.0g, "
    "lily-of-the-valley 1.8g, tuberose 1.3g, freesia 1.1g, plum "
    "1.0g, orchid 0.8g, violet 0.6g; checkpoint 25.3g. Top last: "
    "pear 1.5g, magnolia 1.1g, melon 1.0g, peach 0.9g, mandarin "
    "0.5g, bergamot 0.3g, smallest because it shouts; checkpoint "
    "30.6g fragrance. If any supplier IFRA limit is lower, cut "
    "that note to the limit and top up with alcohol. Cap, shake "
    "daily the first week, cure cool and dark 28 days; paper-test "
    "day 7 and 21, pear first, jasmine-rose heart, vanilla-musk "
    "trail. Patch test one spray on your inner forearm, wait 24 "
    "hours, wash off if it itches."
)


def main():
    # Gate: UTF-8 text of 1 to 900 characters, not only white space.
    assert 1 <= len(RECIPE) <= 900
    assert RECIPE.strip() == RECIPE
    for note in ("pear", "melon", "magnolia", "peach", "mandarin",
                 "bergamot", "jasmine", "lily-of-the-valley", "tuberose",
                 "freesia", "rose", "orchid", "plum", "violet", "musk",
                 "vanilla", "cedar", "blackberry"):
        assert note in RECIPE, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
