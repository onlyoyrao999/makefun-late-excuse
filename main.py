import os

ENTRY = "I was ready on time, but my Roomba ate one shoelace and dragged me room to room like it was giving a house tour."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
