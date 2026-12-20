"""
The Funniest One-Line Text From Your Alarm Clock After the Fifth Snooze
========================================================================

Entry line (127 characters, hard limit 140):
    Snooze #5, 7:42, alarm text: 'You promised 6 a.m. gym last night, but your blanket is already training for the 9 a.m. standup.'

Why this construction, beat by beat
------------------------------------
Beat 1 -- "Snooze #5, 7:42, alarm text:"
    The bounty premise is the fifth snooze, so the line must establish
    that count immediately rather than hoping the reader infers it.
    "#5" is shorter than "fifth" and reads like a phone notification,
    which suits a text message from an alarm clock -- and the words
    "alarm text" make the bounty premise explicit in two words. The concrete time
    7:42 does quiet work: five nine-minute snoozes from a 6:57 alarm
    lands exactly there, so the arithmetic feels lived-in even if no
    reader ever checks it. Specific times are a hallmark of winning
    one-liners because they turn a generic morning into one morning.

Beat 2 -- "'You promised 6 a.m. gym last night,"
    This is the accusation, and it is deliberately self-directed.
    Last-night self is the optimist who set the alarm; morning self
    is the traitor. The alarm clock is merely quoting the promise
    back, which makes it a witness rather than a scold. "6 a.m. gym"
    is a specific, common, and slightly delusional promise -- more
    vivid than "you promised to get up early," and it sets up a
    training vocabulary that the punchline can reuse.

Beat 3 -- "but your blanket is already training"
    The turn. The blanket, the very object preventing the workout,
    is described as the one doing the training. That inversion is
    the single gag of the line: the exercise is happening, just to
    the wrong participant. "Already" adds insult -- the blanket is
    not even waiting for permission, it has started without you.

Beat 4 -- "for the 9 a.m. standup.'"
    The punch lands in the last few words. Training "for the gym"
    would be expected; training "for the 9 a.m. standup" reframes
    staying in bed as preparation for work, which is the exact lie
    a snoozer tells themselves. "Standup" sharpens it further: the
    one meeting that requires standing, trained for horizontally. The second concrete time brackets
    the morning: 6 a.m. was the fantasy, 7:42 is the reality, and
    9 a.m. is the deadline now quietly approaching. Three times,
    one arc, no explanation needed.

Rejected angles
---------------
1.  "I give up, set me for tomorrow" -- the alarm quitting is the
    most obvious take and explains its own joke.
2.  Threats about calling the boss -- shifts blame to a third
    party and loses the self-deprecating confession tone.
3.  Dream-sequence jokes -- require setup the 140-character limit
    cannot afford, and the scene stops being a text message.
4.  Pure insult ("you lazy...") -- no specific prop, no turn, and
    the punch would be an adjective instead of an event.
5.  Coffee as saviour -- warm, but the blanket is funnier because
    it is the accomplice, not the rescue.

Craft constraints honoured
--------------------------
- One line, 127 characters: inside the 110-135 target band and
  safely under the 140-character hard limit.
- One scene (bed, blanket, phone), one gag (the blanket trains),
  no explanatory clause after the punch.
- Specific numbers and props throughout: snooze #5, 7:42,
  6 a.m. gym, blanket, 9 a.m. standup.
- Self-deprecating rather than accusatory toward anyone else.
- The alarm speaks in a text-message register: clipped opening,
  quoted speech, full stop at the end.

Program behaviour
-----------------
Running this module writes the entry line to /output/entry.txt,
creating the directory if needed. If /output is not writable
(for example, when run locally without permissions), it falls
back to ./entry.txt in the current working directory so the
entry is never lost. The chosen path and the line itself are
printed to stdout for verification.
"""

import os

# The entry line. Keep this exactly in sync with README.md.
# Character count: 127 (limit: 140).
LINE = (
    "Snooze #5, 7:42, alarm text: 'You promised 6 a.m. gym last night, "
    "but your blanket is already training for the 9 a.m. standup.'"
)

# Preferred output location required by the bounty format.
OUTPUT_PATH = "/output/entry.txt"

# Local fallback used only when /output cannot be created or written.
FALLBACK_PATH = "./entry.txt"


def write_entry() -> str:
    """Write LINE to /output/entry.txt, falling back to ./entry.txt.

    Returns the path that was actually written so callers (and the
    console output) can report it honestly.
    """
    try:
        # Ensure the output directory exists before opening the file.
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
        return OUTPUT_PATH
    except OSError:
        # /output unavailable (permissions, read-only FS, local run):
        # keep the entry safe in the current directory instead.
        with open(FALLBACK_PATH, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
        return FALLBACK_PATH


def main() -> None:
    """Write the entry and print where it went, plus the line itself."""
    path = write_entry()
    print(path)
    print(LINE)


if __name__ == "__main__":
    main()
