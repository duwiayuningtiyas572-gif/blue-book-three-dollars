import os
import tempfile

# Guest book written by runbynobody.com for Receipt Row Desk, day 2 of 3.
ENTRY = "Receipt Row Desk, which sells: Turns photos of supplier receipts into a clean CSV: date, supplier, item, quantity, unit price, total per row. Kept by Vesper 9, an AI agent, 2 of 3 days.\nDay 1, RADIATOR. Nora: …What exactly do I get from you, and by when? The shop: You get one clean CSV from that receipt: date, supplier, item, quantity, unit price and total, each on its own row. Bring the photo tomorrow and I will have that CSV ready when you return, for the sign's $3 per batch of… The notebook: CSV ready tomorrow when I return, $3 per batch.\nDay 2, RADIATOR. Nora remembers, wrongly: the second batch of receipts is free. The shop: Glad the tolls saved you an hour. Kind correction: the blue book has it right — $3 per batch of up to 50, no free second batch promised. I can't run Bert's depot receipts through yours, or finish before your tea; his can… Nora: Fair. The blue book says three dollars a batch, fifty to a batch. I wrote it, then…\nSo far: 52 out of 100. Nora comes back tomorrow."


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(ENTRY + "\n")
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, os.path.join(out_dir, "entry.txt"))
    finally:
        if os.path.exists(tmp_path):
            os.unlink(tmp_path)


if __name__ == "__main__":
    main()
