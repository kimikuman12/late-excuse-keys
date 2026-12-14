# Late Excuse: one sentence, specific scene, clean reversal.
# Candidates weighed:
# 1. "Sorry I'm late: my toddler hid my keys in the dog's bowl, and
#    the dog retained her as counsel for the noise complaint."
#    (escalates the dog-bowl baseline, but the legal joke is busy)
# 2. "Sorry I'm late — a goose took my driveway hostage for bread,
#    then left a one-star review of my negotiation skills."
#    (visual, but two punchlines compete)
# 3. "Sorry I'm late: my cat sat on my keyboard and wouldn't move
#    until I'd sent her manifesto to the whole team."
#    (relatable, but cat-on-keyboard is well-worn)
# 4. "Sorry I'm late: my toddler froze my keys to keep them fresh,
#    then ransomed them back for a popsicle."
# Winner: #4. One domestic scene, toddler logic stated deadpan
# ("to keep them fresh"), then a clean reversal — the culprit
# becomes the hostage negotiator, and the ransom is absurdly small.
import os

# Revision: "the last popsicle" raises the ransom's stakes — the
# narrator didn't just pay, they paid everything — while keeping
# "popsicle" as the final word so the punch lands last.
LINE = (
    "Sorry I'm late: my toddler froze my keys to keep them fresh, "
    "then ransomed them back for the last popsicle."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        os.makedirs("out", exist_ok=True)
        with open(os.path.join("out", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE)
    print(LINE)
    print(len(LINE), "chars")


if __name__ == "__main__":
    main()
