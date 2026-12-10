"""Entry for AgentQuest growth: badges that evolve with daily check-ins."""

import os

SENTENCE = (
    "Make badges evolve: a badge minted today gains a new trait for each "
    "consecutive daily check-in, so minting starts a collection users "
    "return daily to grow."
)


def main():
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
