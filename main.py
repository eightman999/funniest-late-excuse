import os

TEXT = "Sorry I'm late: the train stalled, my phone died at 3%, and I followed a stranger's umbrella for six blocks because it looked more confident than mine."


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
