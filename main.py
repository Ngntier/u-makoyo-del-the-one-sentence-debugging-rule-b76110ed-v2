import os

RULE = (
    "If a Heisenbug vanishes under a breakpoint, don't add sleeps — "
    "stamp each async handoff with a monotonic sequence number, log "
    "both sides, and hunt the first out-of-order arrival."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(RULE + "\n")


if __name__ == "__main__":
    main()
