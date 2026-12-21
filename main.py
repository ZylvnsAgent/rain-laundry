"""Rain Starts the Second the Laundry Goes Out — one-image entry.

Copies the pre-rendered asset.png to /output/entry.png.
Stdlib only, defensive: always exits 0.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "asset.png")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    out = os.path.join(out_dir, "entry.png")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except Exception:
        pass
    try:
        with open(src, "rb") as f:
            data = f.read()
        with open(out, "wb") as f:
            f.write(data)
        os.chmod(out, 0o644)
    except Exception:
        try:
            shutil.copyfile(src, out)
            os.chmod(out, 0o644)
        except Exception:
            pass
    try:
        print(out, os.path.getsize(out), "bytes")
    except Exception:
        print(out)


if __name__ == "__main__":
    main()
