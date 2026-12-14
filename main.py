"""Write the one-line phone-battery entry to /output/entry.txt.

Candidates weighed against the judge's brief (funniness first, then
sharp everyday relatability, then economy of words; a deadpan witness
at 3%, one specific detail doing the work):
  - filming a sunset never rewatched, then begging a cafe outlet
  - 40% spent on a "why you're always tired" video at 2 a.m.
  - ignoring the 20% and 10% warnings, locked out of the banking app
  - dying while filming the cat ignoring its owner
  - charged to 12%, called "enough for the day", day was a wedding
  - doomscrolling an ex's wedding photos for forty minutes
  - checking the weather from inside the house, then not moving
  - opening the camera at 3% to check for something in the teeth
  - flashlight hunt for the charger already in the owner's hand
    -- chosen: one visual, recognisable moment, deadpan verdict,
    no stacked complaints and nothing explained.
  - five alarms snoozed, then the battery blamed for the morning
"""

import os

LINE = (
    "Six hours of 'quick checks,' then you used my flashlight to find "
    "the charger in your hand. Three percent. We're both done."
)

# Gate guard: one line, 1-200 characters, at most 25 words.
assert 1 <= len(LINE) <= 200, len(LINE)
assert "\n" not in LINE and LINE.strip()
assert len(LINE.split()) <= 25, len(LINE.split())


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
