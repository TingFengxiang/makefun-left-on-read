text = 'I left you on read because my thumb opened your message, my heart needed a draft, and my courage is still typing.'
import os


def main() -> None:
    """Write the judged one-liner to /output/entry.txt and echo it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
