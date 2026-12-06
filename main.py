"""The 2027 Chaos Forecast Open entry.

Writes one forecast line about the 2027 economic crisis to
/output/entry.txt. The line: by March 2027 the landlord texts that rent
is up 40%, and the tenant answers with the bridge line. The line is
exactly 110 characters, inside the 1-140 gate, written with no trailing
newline so the file is byte-identical to the line itself.
"""

import os

LINE = "By March 2027 your landlord texts 'rent's up 40%' and you reply: 'Cool, which bridge are we living under now?'"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
