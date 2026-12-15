import os

LINE = "Deployed Friday 16:58; pager read 'minor' 214 times, so Monday's standup opens with my weekend invoice: two sunsets, one wedding dance."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
