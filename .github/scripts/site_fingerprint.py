import hashlib
import pathlib
import sys

root = pathlib.Path(sys.argv[1]).resolve()
if not root.is_dir():
    raise ValueError("Site directory not found")

manifest = root / "site-version.sha256"
files = sorted((p for p in root.rglob("*") if p.is_file() and p != manifest), key=lambda p: p.relative_to(root).as_posix())
if not files:
    raise ValueError("Empty site directory")

digest = hashlib.sha256()
for path in files:
    relative = path.relative_to(root).as_posix()
    file_hash = hashlib.sha256(path.read_bytes()).hexdigest()
    digest.update((file_hash + "  " + relative + "\n").encode("utf-8"))

fingerprint = digest.hexdigest()
manifest.write_bytes((fingerprint + "\n").encode("ascii"))
print("Files:", len(files))
print("Site SHA256:", fingerprint)
