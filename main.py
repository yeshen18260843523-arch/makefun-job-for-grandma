"""Explaining cloud engineering at the kitchen table.

Grandma does not need the word 'server'. She knows filing cabinets,
the sky, and photos that must not fall out — so the job description
is rebuilt entirely from objects already in her house and garden.
"""

import pathlib


class KitchenTableExplanation:
    job = "cloud engineer"
    plain_words = (
        "Grandma, I'm a cloud engineer: I fix invisible filing cabinets "
        "in the sky so strangers' photos don't fall out."
    )

    def say_it(self):
        words = self.plain_words.split()
        if len(words) > 25:
            raise ValueError(f"{len(words)} words is too many for one breath")
        if self.plain_words.count(".") + self.plain_words.count("!") > 1:
            raise ValueError("one sentence only, or Grandma asks questions")
        print(self.plain_words)
        try:
            folder = pathlib.Path("/output")
            folder.mkdir(parents=True, exist_ok=True)
            (folder / "entry.txt").write_text(
                self.plain_words + "\n", encoding="utf-8"
            )
        except OSError:
            pass


KitchenTableExplanation().say_it()
