"""Rename the team photos so every photo is called  initials_category###_letter.
Example: mt_plastic003_b.jpg  (object "mt_plastic003", second shot).

Run:  python rename_photos.py       (first run only shows the plan)
Then set DRY_RUN = False and run it again to rename for real.
"""
import csv
import re

import config

INITIALS = "mt"          # change to your own initials (lowercase letters only)
SHOTS_PER_OBJECT = 1    # photos in a row of the same object
DRY_RUN = False           # True = only print the plan

assert re.fullmatch(r"[a-z]+", INITIALS), "INITIALS must be lowercase letters only"
assert 1 <= SHOTS_PER_OBJECT <= 26


def natural_key(path):
    # IMG_0999 comes before IMG_1000
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", path.name)]


plan = []
for category in config.CATEGORIES:
    folder = config.OUR_PHOTOS_DIR / category
    pattern = re.compile(rf"{INITIALS}_{category}(\d+)_[a-z]$")

    files = [p for p in folder.iterdir()
             if p.is_file() and p.suffix.lower() in config.IMAGE_TYPES]
    done = [p for p in files if pattern.match(p.stem)]
    todo = sorted((p for p in files if not pattern.match(p.stem)), key=natural_key)
    skipped = [p.name for p in folder.iterdir()
               if p.is_file() and not p.name.startswith(".") and p.suffix.lower() not in config.IMAGE_TYPES]

    number = max((int(pattern.match(p.stem).group(1)) for p in done), default=0)
    for i, path in enumerate(todo):
        if i % SHOTS_PER_OBJECT == 0:
            number += 1
        shot = "abcdefghijklmnopqrstuvwxyz"[i % SHOTS_PER_OBJECT]
        plan.append((path, folder / f"{INITIALS}_{category}{number:03d}_{shot}{path.suffix.lower()}"))

    print(f"{category}: {len(todo)} to rename, {len(done)} already named", end="")
    print(f", skipped (not JPG/PNG): {skipped}" if skipped else "")

for old, new in plan[:12]:
    print(f"  {old.name}  ->  {new.name}")
if len(plan) > 12:
    print(f"  ... and {len(plan) - 12} more")

if DRY_RUN:
    print("\nDRY_RUN is True, so nothing was renamed. Set DRY_RUN = False to rename.")
else:
    # two steps, so a new name never lands on a file that has not been renamed yet
    temporary = [(old, old.with_name(f"__tmp_{n}{old.suffix}"), new) for n, (old, new) in enumerate(plan)]
    for old, tmp, _ in temporary:
        old.rename(tmp)
    for _, tmp, new in temporary:
        tmp.rename(new)
    log = config.ROOT / "data" / "rename_log.csv"
    with open(log, "a", newline="") as f:
        csv.writer(f).writerows((old.name, new.relative_to(config.OUR_PHOTOS_DIR).as_posix()) for old, new in plan)
    print(f"\nRenamed {len(plan)} photos. Old and new names are in {log.name}.")
