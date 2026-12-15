"""Write the 5 a.m. alarm-clock text to the output folder."""

import os

LINE = "5:00 a.m. - Priya, you set me after two glasses of wine and called it 'the new me'; she left a note saying good luck."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        out_dir = "/output"
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
