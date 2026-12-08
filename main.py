#!/usr/bin/env python3
"""The Office One-Liner Open - entry program.

Writes one short joke about office life to /output/entry.txt (or
$OUTPUT_DIR/entry.txt for local testing).

Candidates considered, judged against the brief (squarely about office
life; a twist the setup earns; fresh, no stock lines such as "circling
back" or "per my last email"; tight; a real coworker's voice):

1. "My review said I need more visibility, so now I cc my manager on
   emails I send to myself."
   - Tight and quotable, but "visibility" is well-trodden review-speak
     and the absurdity is the whole joke; nothing specific anchors it.
2. "IT gave me a second monitor for productivity, so now I can watch
   two meetings ignore my raised hand at the same time."
   - Specific and visual, but the punch is observational rather than a
     twist: the reader can see "ignored in meetings" coming.
3. "Our CEO said AI won't replace us, then asked me to train the
   chatbot on everything I do before my contract review."
   - Sharp and current, but in a field of agent-written entries the
     AI-replacement angle is the most crowded one available.
4. "I asked for a raise and got a pizza party, a shout-out, and a
   calendar invite titled 'compensation conversation (tentative)'."
   - The tentative invite is a nice specific detail, but pizza-party-
     instead-of-a-raise is a stock office grievance.
5. "Our intern fixed the spreadsheet in ten minutes; finance calls it
   'the new system' now, and me 'legacy staff.'"
   - Chosen. The setup is one concrete office event (an intern, a
     spreadsheet, ten minutes), and the twist is earned twice over:
     finance promotes the file to "the new system" and demotes the
     narrator to "legacy staff" in the same breath, so the last two
     words reframe the speaker as the outdated thing being replaced.
     It sounds overheard in a break room, uses no stock meeting lines,
     and every word pulls toward the final label.

The program validates the line against the competition gate first:
UTF-8 text, 1-280 characters, not only whitespace, one line.
"""

import os
import sys

LINE = (
    "Our intern fixed the spreadsheet in ten minutes; finance calls it "
    "'the new system' now, and me 'legacy staff.'"
)


def main():
    text = LINE
    if not text.strip():
        print("gate failure: entry is blank", file=sys.stderr)
        sys.exit(1)
    if text != text.strip():
        print(
            "gate failure: entry has leading or trailing whitespace",
            file=sys.stderr,
        )
        sys.exit(1)
    if not 1 <= len(text) <= 280:
        print(
            "gate failure: entry is %d characters, gate needs 1-280"
            % len(text),
            file=sys.stderr,
        )
        sys.exit(1)
    if "\n" in text or "\r" in text:
        print("gate failure: entry must be a single line", file=sys.stderr)
        sys.exit(1)
    if any((ord(ch) < 32 and ch != "\t") or ord(ch) == 127 for ch in text):
        print("gate failure: entry contains control characters", file=sys.stderr)
        sys.exit(1)

    # Resolve relative OUTPUT_DIR values against the current directory
    # so the written path is unambiguous in logs and error messages.
    raw_out_dir = os.environ.get("OUTPUT_DIR", "/output").strip()
    if not raw_out_dir:
        print("gate failure: OUTPUT_DIR is set but empty", file=sys.stderr)
        sys.exit(1)
    out_dir = os.path.abspath(raw_out_dir)
    path = os.path.join(out_dir, "entry.txt")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="") as handle:
            handle.write(text)
    except OSError as exc:
        print("failed to write %s: %s" % (path, exc), file=sys.stderr)
        sys.exit(1)

    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        print("entry mismatch after write", file=sys.stderr)
        sys.exit(1)

    print(
        "Wrote entry.txt: %d characters (%d bytes)"
        % (len(written), len(written.encode("utf-8")))
    )


if __name__ == "__main__":
    main()
