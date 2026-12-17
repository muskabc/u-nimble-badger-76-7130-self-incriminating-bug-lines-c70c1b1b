"""One self-incriminating bug-report subject line.

Draft pool, judged against the brief (ordinary reader, reporter's blunder
unmistakable, one breath, turn in the last few words, concrete and fresh):

1. "BUG: Voice assistant calls Mum every time I shout for my dog, who I
   renamed Call Mum"
   KEEP as a finalist: instantly visual, cause and effect are airtight,
   and the last two words are the turn. Risk: renaming-a-pet pranks are
   a familiar joke shape, so it may feel stock next to something odder.
2. "BUG: Smart lock won't let me in since I changed the code to my
   birthday, then lied about my age everywhere"
   KILL: clever, but the reader has to do a small logic sum (which
   birthday did he forget?) before laughing; one breath suffers.
3. "BUG: Calendar invited my boss to my nap after I shared an event
   titled 'Important Meeting With Pillow'"
   KEEP as a finalist: boss + pillow is a clean image and the title
   lands last. Risk: sharing a calendar event is a slightly techy step
   for a reader who has never opened a bug tracker.
4. "BUG: Email auto-replied 'I'm dead' to my boss after I set it for
   Halloween and forgot until January"
   KILL: funny dates, but auto-reply setup needs explaining and the
   reporter reads as forgetful rather than gloriously at fault.
5. "BUG: App won't recognise my face since I shaved one eyebrow off
   for a bet"
   KILL: good picture, weak blame -- the app arguably should cope,
   so the fault is not unmistakable enough.
6. "BUG: App deleted my 10,000 photos after I pressed 'Free up space'
   hoping it meant emotionally"
   KILL: "emotionally" is a nice tail, but pressing a normal button
   makes the app look like the villain, not the reporter.
7. "BUG: I now have one contact called Everyone after merging 312
   people to tidy up"
   KEEP as a finalist: no tech knowledge needed, the absurd result
   arrives first, the specific 312 makes it concrete, and "to tidy
   up" is a motive twist in the final words. Nobody else caused this.
8. "BUG: App won't let me delete my account since I set the security
   question to 'guess' and the answer to 'no'"
   KILL: sharp tail, but security questions are exactly the stock
   computer joke the brief warns against.

Revision after a head-to-head re-read: the dog line was the first
pick, but it loses to the contacts line on the brief's own order.
Both are on-subject and self-incriminating; the contacts line needs
zero product knowledge (everyone has contacts, not everyone shouts
at a voice assistant), it is shorter in one breath, and merging 312
people into "Everyone" to tidy up is a fresher, more specific silly
mistake than a renamed-pet prank. The boss-and-pillow line stays
third: its laugh needs the calendar-sharing step. Final choice is
therefore the contacts line, unchanged from the draft -- tightening
it further ("one contact, Everyone") dropped the first-person
complaint voice that makes it read as a real bug subject.
"""

import os
import stat
from pathlib import Path

LINE = "BUG: I now have one contact called Everyone after merging 312 people to tidy up"
MAX_CHARS = 200


def destination() -> Path:
    override = os.environ.get("ENTRY_OUTPUT_PATH")
    if override:
        return Path(override)
    return Path("/output/entry.txt")


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line must not be blank"
    assert "\n" not in LINE, "entry must be a single line"

    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    try:
        os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    except OSError:
        pass  # Permissions are best-effort; never fail the run over them.


if __name__ == "__main__":
    main()
