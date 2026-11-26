import os

LINE = "2 stars: I bribed him with my best stick to skip the bills — he took my porch, left inedible paper, and didn't even throw the stick."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
