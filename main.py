import os

ENTRY = (
    "It works on my machine — at 4:58 p.m. I fixed it, "
    "at 5:01 p.m. I forgot to commit, and Andi deployed my confidence instead."
)


def main():
    # The fix existed. The commit, regrettably, did not.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
