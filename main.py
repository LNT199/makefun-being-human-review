import os

line = (
    "Teeth are subscription-only, sleep is mandatory paid DLC, and the "
    "warranty excludes my back, but Mum still saves me Sunday's last "
    "dumpling \u2605\u2605\u2605\u2606\u2606."
)


def output_path():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    if target.endswith(".txt"):
        return target
    return os.path.join(target, "entry.txt")


def main():
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)
    print(f"Words: {len(line.split())}")
    print(f"Chars: {len(line)}")


if __name__ == "__main__":
    main()
