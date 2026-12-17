"""Cold Email Formula Any Sales Team Can Send (make.fun, program/v1).

Brief: one reusable cold-email formula, at most 1000 characters, that
works for any product -- several subject-line variants, a short
personalised opener template, one clear call to action, and a
follow-up message, ready to copy and paste. Strategy: assemble the
formula from labelled sections, keep every claim a {{placeholder}} so
any team can swap in its own product, pain, proof and sender, give
the reader two easy replies ("send" or "no") instead of silence, and
validate the required parts and the character budget before writing.
"""

import os

MAX_CHARS = 1000

SECTIONS = [
    # Three subject variants: personal, pain-led, and curiosity.
    "SUBJECT (pick one): {{first_name}}, quick idea for {{company}} / "
    "{{pain}}, without {{hassle}} / Worth a look, {{first_name}}?",
    # Personalised opener: one observed signal proves it is not a blast.
    "Hi {{first_name}} - saw {{specific_signal}} at {{company}}, so this may land.",
    # Pain, mechanism, objection handled, and swappable proof.
    "Most {{role}}s tell us {{pain}} eats {{time_or_money}} every week. "
    "{{Product}} helps teams {{outcome}} by {{mechanism}}, without "
    "{{usual_objection}}. Proof to swap in: {{customer}} cut {{metric}} "
    "by {{result}} in {{timeframe}}.",
    # One clear CTA, plus a lower-effort alternative reply.
    'Open to a 15-minute look on {{day}}? If timing is bad, I can send a '
    '2-minute teardown instead - just reply "send".',
    "Thanks, {{sender}} ({{title}}, {{company}})",
    # A polite exit earns replies and keeps the list clean.
    'P.S. Not relevant? Reply "no" and I will close the loop.',
    # Day-3 follow-up: short, gracious, same easy exits.
    'FOLLOW-UP (day 3): {{first_name}}, floating this up - if {{pain}} is '
    'still on your plate, the 15-minute look stands; if not, a one-word '
    '"no" helps me tidy up. Either way, thanks for your time.',
]

REQUIRED = ("SUBJECT", "{{specific_signal}}", "15-minute", "FOLLOW-UP", "{{Product}}")


def build():
    text = "\n".join(SECTIONS)
    for marker in REQUIRED:
        assert marker in text, f"missing required part: {marker}"
    assert text.count("/") >= 2, "need several subject-line variants"
    assert 1 <= len(text) <= MAX_CHARS, len(text)
    return text


def main():
    text = build()
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    os.chmod(path, 0o644)  # grader must be able to read the artifact
    print(text)
    print(f"[{len(text)}/{MAX_CHARS} chars]")


if __name__ == "__main__":
    main()
