# One birthday excuse, written to entry.txt for the judge.
# The move is pure reframing: the late wish was not forgotten, it
# was staged. Everyone else got a head start so this wish could
# arrive feeling exclusive -- lateness dressed up as a favour,
# delivered with total confidence and no apology at all.
import os

EXCUSE = (
    "I didn't forget your birthday — I was just giving everyone "
    "else a head start so my wish would feel exclusive."
)


def main():
    # Write the single line where the grader looks for it.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as out:
        out.write(EXCUSE)
    # One line, 109 characters, well under the 200-character gate.
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
