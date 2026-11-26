#!/usr/bin/env python3
"""
Fake Rich Presence: "Playing Grand Theft Auto VI" (cover art + logo banner).
Requires Discord Desktop on the SAME PC.

Usage:
  python gta6_presence.py                     # random session rotation
  python gta6_presence.py --custom "as Jason" # custom status text
  python gta6_presence.py -t 120              # fake 2 hours already elapsed
Stop: Ctrl+C.
"""
import sys, time, random
from pypresence import Client, exceptions

APP_ID = "1521692255516098740"   # "GTA VI" Discord app
LARGE  = "gta6_logo"             # asset you upload (see README)
STATES = ["Exploring Vice City", "Ocean Beach", "Free Roam - Leonida Keys",
          "Vice City Downtown", "Watching the sunset over Ocean Drive"]

def main():
    txt, offset = None, 0
    args = sys.argv[1:]
    if "-t" in args:
        i = args.index("-t")
        offset = int(args[i+1]) * 60
        del args[i:i+2]
    if "--custom" in args:
        i = args.index("--custom")
        txt = args[i+1]
        del args[i:i+2]

    c = Client(APP_ID)
    c.start()
    start = int(time.time()) - offset
    print("Connected. Showing 'Playing Grand Theft Auto VI'. Ctrl+C to stop.")

    try:
        while True:
            try:
                c.set_activity(
                    state=txt if txt else random.choice(STATES),
                    details="Grand Theft Auto VI",
                    large_image=LARGE, large_text="Grand Theft Auto VI",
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
