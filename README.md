# gtaiv-presence

Fake Discord Rich Presence: shows **"Playing Grand Theft Auto IV"** on your profile without the game running.

## Usage
Requires Discord Desktop running on the same PC.

```bash
pip install pypresence
python gtaiv.py                          # idle status (random rotation)
python gtaiv.py --custom "as Niko Belic" # custom status text
python gtaiv.py --state "Doing a Mission"
```

Stop with Ctrl+C. Presence clears automatically when the script exits.
