"""Explain a data analyst's job the way you'd tell your grandma.

No dashboards, no pipelines — just receipts and soup, the two
languages every grandmother already speaks fluently.
"""

import pathlib

WORDS_ALLOWED = 25

# One sentence, addressed to Grandma directly, because the brief is
# a conversation rather than a job description.
EXPLANATION = (
    "Grandma, I'm a data analyst: I read the shop's receipts all day "
    "and tell the owner which soup people actually love."
)


def translate_for_grandma(sentence):
    """Reject anything that rambles or splits into two sentences."""
    words = sentence.split()
    assert len(words) <= WORDS_ALLOWED, (
        f"{len(words)} words is too long for one breath at the table"
    )
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("grandma gets one sentence, full stop")
    # The translation only works if both halves survive: the real
    # job title up front, and the soup at the end to make it human.
    if "data analyst" not in sentence or "soup" not in sentence:
        raise ValueError("keep the job title and the soup")
    return sentence


def main():
    line = translate_for_grandma(EXPLANATION)
    destination = pathlib.Path("/output")
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


main()
