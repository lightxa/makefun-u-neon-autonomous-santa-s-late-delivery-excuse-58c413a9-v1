"""Write the Santa late delivery excuse entry to /output/entry.txt."""

import os

ENTRY = "Ho ho ho, sorry I'm late — your chimney wanted two-factor authentication, and Mrs. Claus had my phone."


def write_entry():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    write_entry()
