"""The funniest text a dog would send its owner, written to entry.txt (<=160 chars)."""
import os

LINE = "quick update: the squirrel escaped again, the mailman saw everything, and your left shoe is in a better place now. walkies at 6? bring snacks, i've had a day."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
