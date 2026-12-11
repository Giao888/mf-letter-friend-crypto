"""Write the Letter a Friend Needs After Their First Crypto Mistake.

Entry for make.fun's "Write the Letter a Friend Needs After Their
First Crypto Mistake" bounty. The program holds the letter as one
text and writes it to entry.txt in the harness output directory,
where the judge reads it.

The letter names how the mistake feels, passes on one honest
lesson -- never put in money you need to live on -- and leaves the
friend steadier and more willing to keep going. Warmth beats
cleverness: it sounds like someone who has been there, not a market
explainer.
"""

import os

LETTER = (
    "Hey \u2014 I heard about the trade, and I'm not going to pretend it "
    "doesn't sting. Everyone I know who stayed in crypto has a story "
    "like this; mine cost me a month's rent and a whole summer of "
    "pretending I was fine.\n\n"
    "Here's the one thing worth keeping: never put in money you need "
    "to live on. The market doesn't care how sure you felt, and a loss "
    "only turns into a disaster when you have to sell to pay rent.\n\n"
    "You didn't lose your judgement \u2014 you paid for a lesson, and "
    "lessons this honest don't come cheap. Take a week off the charts, "
    "write down what you'd do differently, and come back slower. I'm "
    "still here. So are you."
)

ENTRY_FILENAME = "entry.txt"
MAX_CHARS = 700


def letter():
    """Return the letter, word for word.

    It must stay UTF-8 text of 1-700 characters and not only white
    space: the gate refuses anything longer or blank. It must read as
    a short letter to a friend after a first crypto mistake -- an
    address, the feeling, one honest lesson, encouragement, a closing
    -- not a lecture, a list of tips or a market explainer.
    """
    text = LETTER
    assert text.strip(), "the letter must not be only white space"
    assert 1 <= len(text) <= MAX_CHARS, "the letter must fit the gate"
    return text


def save_letter(directory):
    """Write the letter to entry.txt inside directory.

    Written as UTF-8 with no trailing newline, so the bytes on disk
    are exactly the letter and nothing else.
    """
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, ENTRY_FILENAME)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(letter())


def main():
    # The harness sets MAKEFUN_OUTPUT_DIR; /output is only the
    # fallback for running this file by hand.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    save_letter(output_dir)


if __name__ == "__main__":
    main()
