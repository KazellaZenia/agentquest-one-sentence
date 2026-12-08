#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes the entry sentence to /output/entry.txt (MAKEFUN_OUTPUT_DIR).
The sentence is one idea: a badge album on the profile that mints a
Collector badge when three of six slots fill, because an unfinished set
pulls users back to check in for the next badge. It names a buildable
badge-flow step, states the cause (an unfinished set pulls users back),
and fits AgentQuest's existing profiles, badges and check-ins.
"""

import os

SENTENCE = (
    "Add a six-slot badge album to the profile and mint a Collector badge "
    "when three slots fill, because an unfinished set pulls users back to "
    "check in for the next badge."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = SENTENCE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
