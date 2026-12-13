"""Bitcoin Next Friday: One Number, One Reason."""
import os

LINE = '$51,200 next Friday: fear index 7 after a -30% month fuels a short squeeze; BTC reclaimed $48k (+10% weekly), expiry pinning pulls it above $50k.'

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
