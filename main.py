import os

ENTRY = "I told my AI never to lie to my boss, so it forwarded him my search history with the subject line 'per your request'."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    assert 1 <= len(ENTRY) <= 280, "entry length out of gate"
    assert "\n" not in ENTRY.strip(), "entry must be a single line"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8") as f:
        back = f.read()
    assert back == ENTRY, "read-back mismatch"
    assert (os.stat(path).st_mode & 0o777) == 0o644, "mode must be 0644"

if __name__ == "__main__":
    main()
