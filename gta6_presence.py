#!/usr/bin/env python3
"""
Fake Rich Presence: "Playing Grand Theft Auto VI" — official Discord app ID.
The real GTA VI icon shows on the profile card automatically (comes from the app).
Requires Discord Desktop on the SAME PC.

Usage:
  python gta6_presence.py                      # random session rotation
  python gta6_presence.py --custom "as Jason"  # custom status text
  python gta6_presence.py --ps5                # state text: Playing on PlayStation 5
  python gta6_presence.py -t 120               # fake 2 hours already elapsed
Stop: Ctrl+C.
"""
import sys, time, random
from pypresence import Client, exceptions

APP_ID = "1445160676522856458"   # official "Grand Theft Auto VI" app (discord.com/games page)
STATES = ["Exploring Vice City", "Ocean Beach", "Free Roam - Leonida Keys",
          "Vice City Downtown", "Watching the sunset over Ocean Drive"]

def main():
    txt, offset, ps5 = None, 0, False
    args = sys.argv[1:]
    if "-t" in args:
        i = args.index("-t")
        offset = int(args[i+1]) * 60
        del args[i:i+2]
    if "--ps5" in args:
        ps5 = True
        args.remove("--ps5")
    if "--custom" in args:
        i = args.index("--custom")
        txt = args[i+1]
        del args[i:i+2]

    c = Client(APP_ID)
    try:
        c.start()
    except exceptions.DiscordException:
        sys.exit("ERROR: Discord IPC pipe not found. Open Discord Desktop first (same PC), then rerun.")
    start = int(time.time()) - offset
    print("Connected. Showing 'Playing Grand Theft Auto VI'"
          + (" on PlayStation 5" if ps5 else "") + ". Ctrl+C to stop.")

    try:
        while True:
            if txt:
                state = txt
            elif ps5:
                state = "Playing on PlayStation 5"
            else:
                state = random.choice(STATES)
            try:
                c.set_activity(
                    state=state,
                    details="Grand Theft Auto VI",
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
