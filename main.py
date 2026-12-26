# Santa's backup reindeer naming contest (make.fun entry)
import os

line = "Retainer—Santa's backup reindeer, billing six carrots an hour just to stay sober on Christmas Eve."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
