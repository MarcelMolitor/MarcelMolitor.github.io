"""Build the MOL-ECS-001 candidate archive from an exact Git source snapshot."""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import subprocess
import zipfile

MANIFEST = "research-notes/cb2-release-0.1.0-rc.1.json"

def build(root, output, ref):
    def git(*args):
        return subprocess.check_output(["git", "-C", str(root), *args])
    commit = git("rev-parse", "--verify", ref + "^{commit}").decode().strip()
    raw = git("show", f"{commit}:{MANIFEST}")
    manifest = json.loads(raw)
    files = {MANIFEST: raw}
    for entry in manifest["entries"]:
        path = entry["path"]
        p = PurePosixPath(path)
        if p.is_absolute() or ".." in p.parts or path in files:
            raise ValueError(f"Unsafe or duplicate path: {path}")
        data = git("show", f"{commit}:{path}")
        blob = hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()
        if blob != entry["git_blob_sha"]:
            raise ValueError(f"Git blob mismatch: {path}")
        files[path] = data
    files["SOURCE-COMMIT.txt"] = (commit + "\n").encode()
    files["README-ARCHIVE.txt"] = (
        "MOL-ECS-001 0.1.0-rc.1 — research candidate, not peer reviewed.\n"
        "Synthetic simulations only; no biological validation.\n"
        "License and final authorship metadata pending; no DOI.\n"
        "MODEL-01 solver and MODEL-15 counts reproduced; other studies not fully reproduced.\n"
        "Run the Python scripts in research-notes to verify the core results.\n"
    ).encode()
    files["SHA256SUMS.txt"] = "".join(
        f"{hashlib.sha256(data).hexdigest()}  {name}\n"
        for name, data in sorted(files.items())
    ).encode()
    with zipfile.ZipFile(output, "x", compression=zipfile.ZIP_DEFLATED) as z:
        for name, data in sorted(files.items()):
            info = zipfile.ZipInfo(name, (2026,12,1,0,0,0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            z.writestr(info, data)
    with zipfile.ZipFile(output) as z:
        if z.testzip() is not None or set(z.namelist()) != set(files):
            raise RuntimeError("Archive integrity check failed")
        for name, data in files.items():
            if z.read(name) != data:
                raise RuntimeError(f"Archive content mismatch: {name}")
    print(f"{len(manifest['entries'])} source files verified; {len(files)} archived entries")
    print("Archive SHA256:", hashlib.sha256(output.read_bytes()).hexdigest())

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root", type=Path, default=Path("."))
    p.add_argument("--ref", default="7e2d1c6e56706723fc1b9b4a9d6b16a605ae5ee5")
    p.add_argument("--output", type=Path, default=Path("MOL-ECS-001-0.1.0-rc.1.zip"))
    a = p.parse_args()
    build(a.root, a.output, a.ref)
