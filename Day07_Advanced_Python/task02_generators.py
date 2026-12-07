from pathlib import Path


def matching_lines(filename, keyword):
    """Read one line at a time and yield lines containing the keyword."""
    with Path(filename).open("r", encoding="utf-8") as file:
        for line in file:
            if keyword.lower() in line.lower():
                yield line.rstrip("\n")


# Create a sample large-text file if it does not exist.
sample = Path("sample.txt")
if not sample.exists():
    sample.write_text(
        "Python is easy to learn.\\n"
        "Java is also a programming language.\\n"
        "Python supports generators.\\n"
        "This line is about databases.\\n",
        encoding="utf-8"
    )

search_word = input("Enter keyword to search: ")
for result in matching_lines("sample.txt", search_word):
    print(result)
