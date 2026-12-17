import os

ENTRY = "I quit at 11:47 PM nightly because Mrs Alvarez in 4B streams 4K through the wall on me, and I refuse to be the secret third party in your bandwidth affair."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
