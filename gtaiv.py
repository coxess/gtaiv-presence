#!/usr/bin/env python3
"""
GTA IV fake Rich Presence for Discord.
Shows "Playing Grand Theft Auto IV" (PlayStation style banner, elapsed timer)
without the game running. Requires Discord Desktop on the SAME PC.

Usage:
  python gta4_presence.py            # idle status
  python gta4_presence.py nikobelic  # status text: as Niko Belic
  python gta4_presence.py -t 90      # fake 90 minutes already played (timer offset)
Exit: Ctrl+C (presence clears automatically when the script exits).
"""
import sys, time, random
from pypresence import Client, exceptions

APP_ID   = "888450942394056704"   # official "Grand Theft Auto IV" Discord app
LARGE    = "cover_art"            # GTA IV official art on that app
SMALL    = "ps4"                  # playstation badge asset
STATES   = ["Idle in Broker", "Chilling in Algonquin", "Driving in Bohan",
            "Wandering Alderney", "Doing a Mission", "In a Cab in Broker"]

def main():
    txt, offset = None, 0
    args = sys.argv[1:]
    if "-t" in args:
        i = args.index("-t")
        offset = int(args[i+1]) * 60
        del args[i:i+2]
    if args:
        txt = " ".join(args)

    c = Client(APP_ID)
    c.start()
    start = int(time.time()) - offset
    print(f"Connected to Discord. Showing 'Playing Grand Theft Auto IV'{(' - ' + txt) if txt else ''}. Ctrl+C to stop.")

    try:
        while True:
            try:
                c.set_activity(
                    state=txt if txt else random.choice(STATES),
                    details="Grand Theft Auto IV",
                    large_image=LARGE, large_text="Grand Theft Auto IV",
                    small_image=SMALL, small_text="PlayStation",
                    start=start,
                )
            except exceptions.DiscordException:
                time.sleep(5); c.start()   # Discord restarted -> reconnect
            time.sleep(15)
    except KeyboardInterrupt:
        pass
    finally:
        try: c.close()
        except Exception: pass

if __name__ == "__main__":
    main()
