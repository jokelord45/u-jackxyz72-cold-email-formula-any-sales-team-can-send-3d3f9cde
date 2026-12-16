# SPDX-License-Identifier: MIT
"""Write a reusable cold-email formula to /output/entry.txt."""
import os

ENTRY = """SUBJECT (pick one)
1. [First name], quick idea for [Company]
2. How [peer company] cut [pain] by [result]
3. [Company]'s [trigger] + [pain]?
4. 15 min on [pain], [First name]?

Hi [First name],

Saw [Company] is [trigger: hiring 10 reps / launching X / opening a new market] — congrats. That growth usually strains [pain: onboarding / follow-up / reporting] first.

We help [type of team] [outcome] without [usual hassle]. [Peer company] used [Product] to [measurable result] in [timeframe] — no rip-and-replace, live in [setup time].

Worth a 15-minute look Thursday or Friday? Reply "send times" and I'll share two options; reply "no" and I'll close the loop.

[Your name], [Title] at [Product]

FOLLOW-UP (day 3, same thread)
Floating this up, in case it got buried under the launch. Should I send the two times, or check back next quarter? Either answer helps — thanks either way.
"""

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
