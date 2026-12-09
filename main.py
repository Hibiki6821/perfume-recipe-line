import os

TEXT = 'Madam Moiselle: drown white lilies and one green fig in grape spirit, bruise in a whisper of bergamot, rest it a month in the dark, and bottle it on the first evening of spring.'


def main():
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
