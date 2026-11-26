#!/usr/bin/env python3
"""
Fake Rich Presence: "Playing on PlayStation" (PlayStation 5 / PS Now style).
Shows the PlayStation badge without a console attached.
Requires Discord Desktop on the SAME PC.

Usage:
  python ps_presence.py                      # random PS5 game rotation
  python ps_presence.py "Fortnite"           # one game only (no icon unless you add asset)
  python ps_presence.py --ps4                # show "PlayStation 4" instead of 5
  python ps_presence.py -t 45                # fake 45 min already elapsed
Stop: Ctrl+C.
"""
import sys, time, random
from pypresence import Client, exceptions

APP_ID = "1002429212586627186"   # official "PlayStation" Discord app
STATES = [
    ("Fortnite",              "Battle Royale Solo"),
    ("EA FC 26",              "Ultimate Team"),
    ("Grand Theft Auto V",    "Online Freemode"),
    ("Call of Duty: Warzone", "Battle Royale"),
    ("Minecraft",             "Creative World"),
]

def main():
    txt, ps4, offset = None, False, 0
    args = sys.argv[1:]
    if "-t" in args:
        i = args.index("-t")
        offset = int(args[i+1]) * 60
        del args[i:i+2]
    if "--ps4" in args:
        ps4 = True
        args.remove("--ps4")
    if args:
        txt = " ".join(args)

    c = Client(APP_ID)
    c.start()
    start = int(time.time()) - offset
    label = "PlayStation 4" if ps4 else "PlayStation 5"
    print(f"Connected. Showing 'Playing on {label}'. Ctrl+C to stop.")

    try:
        while True:
            game, sub = (txt, "Playing on " + label) if txt else random.choice(STATES)
            try:
                c.set_activity(
                    state=sub,
                    details=game,
                    large_image="ps_logo",
                    large_text=label,
                    start=start,
                )
            except exceptions.DiscordException:
                time.sleep(5); c.start()
            time.sleep(15)
    except KeyboardInterrupt:
        pass
    finally:
        try: c.close()
        except Exception: pass

if __name__ == "__main__":
    main()
