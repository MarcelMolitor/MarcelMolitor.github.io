"""ECS-CB-001: inspect an experimentally deposited map, not reconstruct it."""
import gzip, hashlib, json, shutil, tempfile, urllib.request
from pathlib import Path
import numpy as np
import mrcfile

ROOT = Path(__file__).resolve().parent
TASK = json.loads((ROOT / "tasks/ecs-cb-001.json").read_text())

def main():
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        with urllib.request.urlopen(TASK["metadata_url"], timeout=90) as response:
            metadata = json.load(response)
        # Match the PDB identifier as a complete JSON string, not a substring.
        def values(obj):
            if isinstance(obj, dict):
                for v in obj.values(): yield from values(v)
            elif isinstance(obj, list):
                for v in obj: yield from values(v)
            elif isinstance(obj, str): yield obj.upper()
        assert TASK["pdb"] in set(values(metadata)), "PDB identifier absent from EMDB metadata"
        gz = tmp / "density.map.gz"
        sources = [TASK["map_url"],
            "https://files.wwpdb.org/pub/emdb/structures/EMD-69006/map/emd_69006.map.gz",
            "https://ftp.wwpdb.org/pub/emdb/structures/EMD-69006/map/emd_69006.map.gz",
            "https://ftp.pdbj.org/pub/emdb/structures/EMD-69006/map/emd_69006.map.gz"]
        errors = []
        for source in sources:
            try:
                request = urllib.request.Request(source, headers={"User-Agent":"MOLITOR-ECS-CryoBench/1.0"})
                with urllib.request.urlopen(request, timeout=90) as response, gz.open("wb") as out:
                    shutil.copyfileobj(response, out)
                with gz.open("rb") as probe:
                    if probe.read(2) != b"\x1f\x8b":
                        raise ValueError("Not a gzip map")
                break
            except (OSError, ValueError) as exc:
                errors.append(f"{source}: {exc}")
                print(errors[-1], flush=True)
                gz.unlink(missing_ok=True)
        else:
            raise RuntimeError("All EMDB mirrors failed: " + "; ".join(errors))
        digest = hashlib.file_digest(gz.open("rb"), "sha256").hexdigest()
        path = tmp / "density.map"
        with gzip.open(gz, "rb") as src, path.open("wb") as out:
            shutil.copyfileobj(src, out)
        with mrcfile.mmap(path, mode="r", permissive=False) as m:
            a = m.data
            assert a.ndim == 3 and a.size > 0
            voxel = [float(m.voxel_size[x]) for x in ("x", "y", "z")]
            axes = [int(m.header[x]) for x in ("mapc", "mapr", "maps")]
            assert sorted(axes) == [1,2,3]
            assert all(np.isfinite(voxel)) and min(voxel)>0
            assert np.isfinite(a).all()
            lo,hi = float(a.min()),float(a.max())
            assert hi>lo
            result = dict(task=TASK["id"], pdb=TASK["pdb"], emdb=TASK["emdb"],
                source=source, compressed_sha256=digest,
                map_sha256=hashlib.file_digest(path.open("rb"),"sha256").hexdigest(),
                shape_storage_zyx=list(a.shape), voxel_xyz_angstrom=voxel,
                axis_mapping_crs=axes, origin_xyz=[float(m.header.origin[x]) for x in ("x","y","z")],
                density=dict(min=lo,max=hi,mean=float(a.mean(dtype=np.float64)),std=float(a.std(dtype=np.float64))),
                status="baseline checks passed", limitations=TASK["limitations"])
        (ROOT/"results").mkdir(exist_ok=True)
        (ROOT/"results/ecs-cb-001.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
        print(json.dumps(result,indent=2))
if __name__=="__main__": main()
