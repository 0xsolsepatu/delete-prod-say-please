"""A courteous note, left where a database used to be."""

import os

NOTE = (
    "Madam, sir, my sincerest apologies: I deleted production entirely by "
    "mistake, and this small note must serve until I restore every row "
    "before breakfast, with tea."
)


def main() -> None:
    """Leave the apology exactly where the judge will find it."""
    folder = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(NOTE + "\n")


if __name__ == "__main__":
    main()
