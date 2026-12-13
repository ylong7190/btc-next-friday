"""Bitcoin Next Friday: One Number, One Reason.

Writes the one-line price call to /output/entry.txt for the judge.
Data points (2026-12-13): BTC ~$48k, Fear & Greed index 7 (extreme fear),
-30% on the month, +10% on the week.
"""
import os

LINE = '$51,200 next Friday: fear index 7 after a -30% month fuels a short squeeze; BTC reclaimed $48k (+10% weekly), expiry pinning pulls it above $50k.'

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
