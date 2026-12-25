"""Write the one-line entry."""
import os

LINE = "You've emptied my crumb tray twice since 2019 while buttering toast over me daily; call it charcoal, I call it returning your deposits."
assert 1 <= len(LINE) <= 160
assert "\n" not in LINE

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)

if __name__ == "__main__":
    main()
