"""Compute and render a checksum-pinned experimental density isosurface."""
import gzip, hashlib, json, shutil, tempfile, urllib.request
from pathlib import Path
import numpy as np
import mrcfile
from skimage.measure import marching_cubes
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

ROOT=Path(__file__).resolve().parent
baseline=json.loads((ROOT/"results/ecs-cb-001.json").read_text())
OUT=ROOT/"results"
with tempfile.TemporaryDirectory() as tmp:
    path=Path(tmp)/"density.map"
    with urllib.request.urlopen(baseline["source"],timeout=120) as response:
        with gzip.GzipFile(fileobj=response) as src,path.open("wb") as dst:
            shutil.copyfileobj(src,dst)
    with path.open("rb") as f:
        assert hashlib.file_digest(f,"sha256").hexdigest()==baseline["map_sha256"],"Map checksum mismatch"
    with mrcfile.open(path,mode="r") as m:
        assert tuple(m.data.shape)==tuple(baseline["shape_storage_zyx"])
        assert [int(m.header[k]) for k in ("mapc","mapr","maps")]==[1,2,3]
        a=np.array(m.data,dtype=np.float32,order='C',copy=True)
        assert a.flags.writeable and a.flags.c_contiguous
        # Explicit exploratory threshold, not depositor-recommended contour.
        level=baseline["density"]["mean"]+3*baseline["density"]["std"]
        assert float(a.min())<level<float(a.max())
        spacing=tuple(reversed(baseline["voxel_xyz_angstrom"]))
        verts,faces,_,_=marching_cubes(a,level=level,spacing=spacing,step_size=2,allow_degenerate=False)
        xyz=verts[:,::-1]
        assert len(faces)>0 and np.isfinite(xyz).all()
        # Save mesh in local grid coordinates, not registered to an atomic model.
        obj=OUT/"ecs-cb-001-surface.obj"
        with obj.open("w") as f:
            f.write("# EMD-69006 local grid coordinates in angstrom; exploratory 3 sigma contour\n")
            for x,y,z in xyz:f.write(f"v {x:.5f} {y:.5f} {z:.5f}\n")
            for i,j,k in faces+1:f.write(f"f {i} {j} {k}\n")
        tri=xyz[faces]
        normals=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0])
        lengths=np.linalg.norm(normals,axis=1)
        normals/=np.maximum(lengths[:,None],1e-12)
        light=np.array([.4,-.5,.75]);light/=np.linalg.norm(light)
        shading=.3+.7*np.abs(normals@light)
        colors=np.clip(np.array([.23,.78,.85])[None,:]*shading[:,None],0,1)
        fig=plt.figure(figsize=(16,9),dpi=120,facecolor="#09111e")
        ax=fig.add_axes([.27,.08,.71,.87],projection="3d",facecolor="#09111e")
        mesh=Poly3DCollection(tri,facecolors=colors,edgecolors="none",linewidths=0)
        ax.add_collection3d(mesh)
        lo=xyz.min(axis=0);hi=xyz.max(axis=0);center=(lo+hi)/2
        radius=max(hi-lo)/2
        for setter,c in zip([ax.set_xlim,ax.set_ylim,ax.set_zlim],center):setter(c-radius,c+radius)
        ax.set_box_aspect((1,1,1));ax.view_init(elev=20,azim=-65);ax.set_axis_off()
        fig.text(.045,.91,"MOLITOR / RESEARCH",color="#83dce8",fontsize=16,weight="bold")
        fig.text(.045,.79,"CB1–Gi",color="#eef6ff",fontsize=40,weight="bold")
        fig.text(.045,.72,"EMD-69006",color="#bed3e5",fontsize=22)
        fig.text(.045,.61,"Experimental density\nMarching cubes\nExploratory contour: 3σ",color="#bed3e5",fontsize=16,linespacing=1.6)
        fig.text(.045,.05,"Deposited map visualization • Not independent reconstruction • Local grid coordinates",color="#bed3e5",fontsize=13)
        image=OUT/"ecs-cb-001-surface.png";fig.savefig(image,dpi=120);plt.close(fig)
        result=dict(task="ECS-CB-001",map_sha256=baseline["map_sha256"],contour=float(level),contour_method="global mean + 3 standard deviations (exploratory)",step_size=2,vertices=len(xyz),triangles=len(faces),mesh_coordinates="local grid, angstrom; not registered to atomic model",mesh=obj.name,image=image.name,limitations="Deposited map isosurface only; no reconstruction, FSC or model validation.")
        (OUT/"ecs-cb-001-surface.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
        print(result)
