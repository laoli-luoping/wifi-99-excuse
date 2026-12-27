"""The router explains the 99 percent drop."""

import os

ENTRY = (
    "Per company policy, the last 1% is a premium feature. "
    "Your download has been respectfully returned to 0% for your convenience."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
