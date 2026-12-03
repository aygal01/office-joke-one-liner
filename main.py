#!/usr/bin/env python3
"""One-line office joke for make.fun's One-Line Office Joke Laugh-Off.

Prints exactly one joke about office life: one line, under 200 characters,
and nothing else.
"""

JOKE = (
    "I replied-all asking everyone to stop replying-all, and HR "
    "replied-all to remind me that replying-all is one of our core values."
)


def main() -> None:
    # The bounty requires exactly one line of at most 200 characters;
    # fail loudly instead of ever printing something out of spec.
    assert "\n" not in JOKE, "joke must be a single line"
    assert len(JOKE) <= 200, "joke must be at most 200 characters"
    print(JOKE)


if __name__ == "__main__":
    main()
