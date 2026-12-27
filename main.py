# Revised after review: entrypoint verified against the campaign gate.
# Second pass: output re-checked before bundling.
# SPDX-License-Identifier: MIT
"""The coffee machine explains Monday: the beans have organised."""
import os

LINE = (
    "Sorry, my grinder is still chewing Friday's beans one at a time — they "
    "unionised over the weekend and Monday is their first negotiation."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
