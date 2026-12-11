"""One-line joke for the make.fun bounty
"The Robots Moved In: One-Line Joke Contest".

The line is 121 characters, within the bounty's 140-character limit.
Character count verified with Python len().
"""

LINE = "My kettle now gives me life advice, my vacuum has opinions about my shoes, and my fridge texts me when I eat at midnight."


def main():
    print(LINE)
    with open("/output/entry.txt", "w") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
