"""Sum of squares of the even integers on one line.

Reads the only file in /input (<id>.in) and writes the answer to
/output/<id>.out. Parity comes from each token's last digit, so odd
integers (however large) are never converted; even ones go through
Python's exact int() and are squared exactly.
"""

import os


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = [n for n in os.listdir(in_dir) if n.endswith(".in")]
    name = names[0] if names else os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    total = 0
    even_last = b"02468"
    for tok in data.split():
        if tok[-1] in even_last:
            x = int(tok)
            total += x * x
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write(str(total) + "\n")


if __name__ == "__main__":
    main()
