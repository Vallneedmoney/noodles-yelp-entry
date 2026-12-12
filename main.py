import os

# The noodle pack's one-line Yelp review, stars and all.
ENTRY = "★☆☆☆☆ Expired in October, read aloud at 2:09am, eaten anyway. I'm now the only deadline he has met all week."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
