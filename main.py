#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson.

Writes one short letter (1-500 characters, UTF-8) to /output/entry.txt.
"""

import os

LETTER = """Dear future me,

Remember the night I sold at a loss just to stop staring at the chart — hands shaking, room dark, the coin I'd sworn to hold for a year gone in one tap?

I kept the promise I made that night: never chase a green candle again. The money came back slower than the panic left, but it came back because I waited.

So when the market screams again, close the app, make tea, and wait for morning.

— me, still learning, still here"""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LETTER)
    print("wrote /output/entry.txt")

if __name__ == "__main__":
    main()
