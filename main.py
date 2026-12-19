import os

LINE = "Prod Is Down (we fixed it; that was the first mistake)"


def main():
    targets = ["/output", "output"]
    for out_dir in targets:
        try:
            os.makedirs(out_dir, exist_ok=True)
            with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
            break
        except OSError:
            continue
    print(LINE)


if __name__ == "__main__":
    main()
