# One packet, one upgrade: bloom the dry seasoning in hot scallion oil
# before any water touches the pan, so the broth is built from sizzling
# aromatics instead of just dissolved powder.
import os

SENTENCE = (
    "Fry the seasoning in scallion oil until it foams, darkens, and smells "
    "of charred allium, then drown it in water and watch the noodles emerge "
    "glossy with smoke and heat."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if not output_dir:
        raise SystemExit("MAKEFUN_OUTPUT_DIR is not set")
    # Gate check: the bounty requires exactly one sentence of at most
    # 180 characters, so refuse to write anything that would not qualify.
    if len(SENTENCE) > 180 or SENTENCE.count(".") != 1:
        raise SystemExit("SENTENCE fails the one-sentence, 180-char gate")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
