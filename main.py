"""Sauvage-inspired DIY EDT recipe entry.

Writes one measured home-blending recipe to /output/entry.txt.
The formula is an original inspired-by blend built from the public
note architecture: bergamot, Sichuan pepper, lavender, star anise,
ambroxan and vanilla.
"""

import os

ENTRY = (
    "Sauvage-inspired EDT, 30 g at 15%. Weigh 10.00 g concentrate: "
    "ambroxan 10% in DPG 4.70 g, bergamot oil FCF 2.80 g, lavender oil "
    "1.40 g, Sichuan pepper oil 0.50 g, vanilla absolute 10% in DPG "
    "0.50 g, star anise oil 0.10 g. Architecture: bright bergamot opens, "
    "peppered lavender forms the heart with a whisper of anise, dry "
    "ambroxan carries the base, trace vanilla only softens it. Warm "
    "ambroxan and vanilla in a 40C water bath until clear; add anise, "
    "pepper, lavender, then bergamot last. Cap, rest concentrate 48 "
    "hours dark. Dilute 4.50 g concentrate in 25.50 g perfumer's alcohol "
    "(96% ethanol): 30.00 g at 15%. Macerate sealed 21 days cool and "
    "dark, shake 10 seconds daily in week one, paper-test at days 7, 14, "
    "21. Safety: patch-test one drop inside the elbow, wait 24 hours; "
    "ethanol is flammable, keep from flames and never heat the finished "
    "bottle; ventilate while mixing; label date and ingredients, store "
    "upright, cool, dark, away from children; stop if skin itches or "
    "reddens."
)


def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
