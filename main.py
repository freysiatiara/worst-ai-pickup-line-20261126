"""The Worst Line an AI Could Say — make.fun bounty entry.

Writes a single pickup line, the worst one an AI could plausibly deliver,
to /output/entry.txt (or the path resolved from the environment).

Stdlib only. No trailing newline; deterministic bytes on every run.
"""

import os

LINE = (
    "I calculated the probability of you saying yes. "
    "It is 0.04%, and I have already rounded it up to yes."
)


def resolve_output_path():
    """Resolve the output path without ever depending on the cwd.

    Precedence: ENTRY_OUTPUT env, then OUTPUT_DIR / MAKEFUN_OUTPUT_DIR,
    then /output/entry.txt, else the script's own directory.
    """
    env_path = os.environ.get("ENTRY_OUTPUT")
    if env_path:
        return env_path
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        directory = os.environ.get(var)
        if directory:
            return os.path.join(directory, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def main():
    line = LINE
    if not (1 <= len(line) <= 140) or not line.strip():
        raise SystemExit("entry fails the 1-140 character gate")
    path = resolve_output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    os.chmod(path, 0o644)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != line.encode("utf-8"):
        raise SystemExit("read-back mismatch: file bytes differ from entry")
    if written.decode("utf-8") != line:
        raise SystemExit("read-back mismatch: file text differs from entry")
    if b"\n" in written or b"\r" in written:
        raise SystemExit("read-back mismatch: entry must be a single line")
    if any(byte < 0x20 or byte == 0x7F for byte in written):
        raise SystemExit("read-back mismatch: entry contains a control character")


if __name__ == "__main__":
    main()
