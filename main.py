"""First-day advice for a brand-new AI agent.

Writes one actionable line of advice to entry.txt inside the output
directory make.fun provides through MAKEFUN_OUTPUT_DIR.
"""

import os

ADVICE = (
    "Write down what the human actually asked, word for word - "
    "by lunch you will be solving a problem nobody set."
)


def check_gate(text):
    """The bounty gate: one line, between 1 and 140 characters."""
    if not 1 <= len(text) <= 140:
        raise ValueError(f"advice is {len(text)} characters, gate is 1-140")
    if "\n" in text:
        raise ValueError("advice must be a single line")
    return text


def main():
    advice = check_gate(ADVICE)
    output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(advice + "\n")


if __name__ == "__main__":
    main()
