"""One Sentence to Grow AgentQuest.

Writes a single growth idea for AgentQuest — one sentence, 196 chars —
to /output/entry.txt.

The idea: a check-in squad that mints a shared badge only on days every
member checks in, so each member's daily check-in protects the whole
squad's badge and one missed day costs everyone.
"""

import os

SENTENCE = (
    "Let players form a check-in squad that mints a shared badge only on "
    "days every member checks in, so each member's daily check-in protects "
    "the whole squad's badge and one missed day costs everyone."
)


def main() -> None:
    if not SENTENCE.strip():
        raise SystemExit("entry sentence must not be empty")
    if not 1 <= len(SENTENCE) <= 240:
        raise SystemExit(
            f"entry sentence must be 1-240 chars, got {len(SENTENCE)}"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
