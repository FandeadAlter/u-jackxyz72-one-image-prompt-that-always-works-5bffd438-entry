"""One reusable image prompt plus the one detail it forces.

The detail sits on the bottom edge of the frame, so it stays visible
whether [subject] is a person, a place, or an object.
"""

PROMPT = (
    "[subject], eye-level, arm's length, plain backdrop, "
    "one strip of masking tape dated in pen on the bottom edge"
)
DETAIL = "masking tape dated in pen"

BANNED = ("stunning", "beautiful", "realistic", "8k", "highly detailed", "masterpiece")


def main() -> None:
    lines = [PROMPT, DETAIL]
    text = "\n".join(lines)
    assert len(lines) == 2
    assert len(PROMPT) <= 140
    assert len(text) <= 140  # gate caps the whole entry text
    assert not any(word in text.lower() for word in BANNED)
    print(text)


if __name__ == "__main__":
    main()
