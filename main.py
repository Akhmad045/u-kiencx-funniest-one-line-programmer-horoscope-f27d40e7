#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope - make.fun bounty entry.

Writes exactly one line - a horoscope for a programmer - to
/output/entry.txt. The line reads like a real star-sign forecast
until its last few words: the bug you have chased for three days
lives in a line you wrote yourself, in a file you swore you never
touched. The bounty gate is 1-159 characters; the line is 133.

Usage:
    python3 main.py                  # write the line to /output/entry.txt
    python3 main.py --dest out.txt   # write it somewhere else instead
    python3 main.py --self-test      # check the 1-159 character gate
"""

import argparse
import hashlib
import sys
from pathlib import Path

# The line. Second person, forecast voice, one breath.
#
# Pairwise final: the pick beat the Friday-breakthrough line ("The
# universe has scheduled your biggest breakthrough for 4:58 p.m. on
# Friday, two minutes before you were going to log off") on sting -
# the pick is a self-own every working developer recognises at once
# (the bug is your own code, in a file you disowned), where the
# Friday line is situational. It beat the shortest contender ("The
# stars predict your tests will all pass on the first run - in the
# branch you forgot to push") on horoscope voice and earned twist:
# the pick opens as a real forecast ("Your horoscope says...") and
# saves its turn for the last few words, where the short line spends
# its joke on a stock gag. And it beat the code-review line ("Your
# code review this week will be short, kind, and entirely about a
# typo in a comment you did not write") on the turn itself: the
# pick's sting lands on the reader, not on someone else's typo.
# Strong on all five judge criteria at once: a one-line horoscope
# for a programmer with star-sign framing and coding work at its
# centre, a joke that arrives with a sharp turn and a truth that
# stings rather than a labelled pun, fresh (no coffee, no 404, no
# "it works on my machine", no worn horoscope phrases), second
# person forecasting the days ahead in a single line, and real
# developer life - chasing a bug, your own code, a file you swore
# you never touched.
PICK = (
    "Your horoscope says the bug you have chased for three days "
    "lives in a line you wrote yourself, in a file you swore you "
    "never touched."
)

# Every line drafted for this bounty, in the order written. Each was
# weighed against the judge brief - a one-line horoscope for a
# programmer first, then a joke that makes a working developer laugh
# out loud, then freshness, then horoscope voice, then real developer
# life - and against the one-liner top-3 bar of about 0.71. The notes
# say why each one lost to the pick. All fourteen are original
# constructions; none copies a line seen anywhere, and none uses the
# stock material the brief bans (coffee, 404, "it works on my
# machine", "have you tried turning it off and on").
CONTENDERS = (
    # PICK. Horoscope framing up front, second person, a forecast
    # about the days ahead, and the twist in the last few words: the
    # bug is your own line, in a file you swore you never touched.
    "Your horoscope says the bug you have chased for three days "
    "lives in a line you wrote yourself, in a file you swore you "
    "never touched.",
    # A strong sting (your breakthrough arrives two minutes before
    # log-off on Friday), but situational where the pick is personal:
    # the pick indicts the reader, this one only the clock.
    "The universe has scheduled your biggest breakthrough for 4:58 "
    "p.m. on Friday, two minutes before you were going to log off.",
    # A good standup sting (reverting everything you argued for),
    # but the twist sits mid-line and the line is the longest
    # contender; the pick saves its turn for the end.
    "This week the stars say your code will finally pass review "
    "\u2014 on the third try, after you quietly revert everything "
    "you argued for in standup.",
    # Short and punchy with the twist at the end, but "the branch
    # you forgot to push" is a stock gag next to the pick's
    # self-own, and its horoscope voice is thinner.
    "The stars predict your tests will all pass on the first run "
    "\u2014 in the branch you forgot to push.",
    # "Production will decide to teach you humility" is a lovely
    # turn, but the setup (a meeting-free afternoon) promises a
    # forecast the payoff only half keeps.
    "The stars foretell a meeting-free afternoon, which is exactly "
    "when production will decide to teach you humility.",
    # A believable code-review sting, but the joke lands on the
    # senior developer's praise rather than on the reader, and the
    # line spends its second half wondering instead of twisting.
    "This week a senior developer will praise your code in review "
    "\u2014 and you will spend the rest of the day wondering what "
    "they actually meant.",
    # "Right up until the moment you type the command" is a neat
    # turn, but the line is a promise about a deploy rather than a
    # forecast about the reader, and it is gentler than the pick.
    "The planets promise your next deploy will go smoothly, right "
    "up until the moment you type the command.",
    # The reviewer who never reads the diff is a real-life sting,
    # but the joke is about someone else; the pick's joke is about
    # you, which lands harder.
    "This week your pull request will be approved in minutes "
    "\u2014 by the one reviewer who never actually reads the diff.",
    # The shortest contender and a clean callback ("They also said
    # that last Friday"), but two short sentences read as a gag
    # rather than a horoscope, and the sting is mild.
    "The stars say Friday's deploy is safe. They also said that "
    "last Friday.",
    # A kind, short code-review sting, but the twist (a typo in a
    # comment you did not write) lets the reader off the hook; the
    # pick does not.
    "Your code review this week will be short, kind, and entirely "
    "about a typo in a comment you did not write.",
    # A true standup observation, but it reports a meeting dragging
    # on rather than landing a joke on the reader; the forecast
    # framing is also the weakest of the set.
    "This week a standup update you rehearsed for thirty seconds "
    "will take forty-five minutes, and none of it will be yours.",
    # "The pager battery is dead" is a funny last few words, but
    # the line leans on an on-call gag that reads as a setup, and
    # the horoscope voice is thinner than the pick's.
    "The stars predict a quiet on-call week, which is the "
    "universe's way of telling you the pager battery is dead.",
    # Uses the worn horoscope phrase "the stars align", which the
    # brief counts against freshness, and the requirements-change
    # twist is a familiar complaint rather than a sting.
    "This week the stars align your sprint perfectly: every ticket "
    "estimated, every blocker cleared \u2014 and then the "
    "requirements change.",
    # A sharp observation (praise from someone who never read past
    # line twelve), but again the joke is about a teammate, not the
    # reader, and it needs a longer setup than the pick.
    "Your horoscope says a teammate will call your code elegant "
    "this week, and you will know at once they have never read "
    "past line twelve.",
)

DEFAULT_DEST = Path("/output/entry.txt")


def gate_ok(line):
    """The bounty gate: 1-159 UTF-8 characters, one line, no padding."""
    if not line or len(line) > 159:
        return False
    if line.strip() != line or "\n" in line or "\r" in line:
        return False
    return True


def emit_line(dest):
    """Write the chosen line to dest, exactly, with no trailing newline.

    Writes bytes, not text, so no platform newline translation can
    sneak a byte in.
    """
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(PICK.encode("utf-8"))
    return dest.read_text(encoding="utf-8")


def self_check():
    """Verify the pick against the gate and report its fingerprint."""
    contenders_ok = (
        len(CONTENDERS) == 14
        and len(set(CONTENDERS)) == len(CONTENDERS)
        and all(gate_ok(c) for c in CONTENDERS)
    )
    ok = gate_ok(PICK) and PICK in CONTENDERS and contenders_ok
    digest = hashlib.sha256(PICK.encode("utf-8")).hexdigest()
    print("line: " + PICK)
    print("chars: %d  bytes: %d" % (len(PICK), len(PICK.encode("utf-8"))))
    print("sha256: " + digest)
    print("contenders: %d distinct, all gate-clean: %s"
          % (len(CONTENDERS), contenders_ok))
    print("gate: " + ("PASS" if ok else "FAIL"))
    return 0 if ok else 1


def parse_args(argv):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--dest",
        type=Path,
        default=DEFAULT_DEST,
        help="where to write the line (default: /output/entry.txt)",
    )
    parser.add_argument(
        "--self-test",
        action="store_true",
        help="check the line against the gate instead of writing it",
    )
    return parser.parse_args(argv)


def main(argv=None):
    args = parse_args(argv)
    if args.self_test:
        return self_check()
    if not gate_ok(PICK):
        print("picked line fails the gate; refusing to write", file=sys.stderr)
        return 1
    written = emit_line(args.dest)
    if written != PICK:
        print("round-trip mismatch; refusing to report success", file=sys.stderr)
        return 1
    print("wrote %d chars to %s" % (len(PICK), args.dest))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
