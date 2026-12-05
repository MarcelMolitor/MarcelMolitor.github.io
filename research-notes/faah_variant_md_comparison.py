#!/usr/bin/env python3
"""Short restrained implicit-solvent MD comparison from archived FAAH endpoints.
Not an equilibrium sampling or mutation free energy calculation."""
import argparse, hashlib, json, math
from pathlib import Path
import numpy as np
import openmm as mm
from openmm import app, unit
from Bio.PDB.vectors import Vector, calc_dihedral

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--pdb",required=True)
    p.add_argument("--angle",type=int,choices=[-60,60,0],required=True)
    p.add_argument("--seed",type=int,required=True)
    args=p.parse_args()
    source=Path(args.pdb)
    archive=json.loads(Path(__file__).with_name("faah-thr129-multistart-result-2026-12-05.json").read_text())
    reference=next((r for r in archive["rows"] if r["target_start_deg"]==args.angle),None)
    pdb=app.PDBFile(str(source))
    atoms=list(pdb.topology.atoms())
    residues=list(pdb.topology.residues())
    assert len(atoms)==8884 and len(residues)==579
    r129=next(r for r in residues if r.chain.id=="A" and r.id=="129")
    r176=next(r for r in residues if r.chain.id=="A" and r.id=="176")
    assert r129.name==("PRO" if args.angle==0 else "THR") and r176.name=="LEU"
    a={t.name:t.index for t in r129.atoms()}
    b={t.name:t.index for t in r176.atoms()}
    start=np.asarray(pdb.positions.value_in_unit(unit.nanometer))
    ca=[t.index for t in atoms if t.name=="CA"]
    platform=mm.Platform.getPlatformByName("CPU")
    platform.setPropertyDefaultValue("Threads","2")
    ff=app.ForceField("amber14-all.xml","implicit/gbn2.xml")
    system=ff.createSystem(pdb.topology,nonbondedMethod=app.CutoffNonPeriodic,nonbondedCutoff=1.6*unit.nanometer,constraints=app.HBonds)
    restraint=mm.CustomExternalForce("0.5*k*((x-x0)^2+(y-y0)^2+(z-z0)^2)")
    restraint.addGlobalParameter("k",1000.)
    for par in ("x0","y0","z0"): restraint.addPerParticleParameter(par)
    for i in ca: restraint.addParticle(i,start[i].tolist())
    system.addForce(restraint)
    integrator=mm.LangevinMiddleIntegrator(300*unit.kelvin,1/unit.picosecond,.002*unit.picoseconds)
    integrator.setRandomNumberSeed(args.seed)
    sim=app.Simulation(pdb.topology,system,integrator,platform)
    sim.context.setPositions(pdb.positions)
    def angle(u,v):
        return float(np.degrees(np.arccos(np.clip(np.dot(u,v)/np.linalg.norm(u)/np.linalg.norm(v),-1,1))))
    def geometry(x):
        distances={str(i):float(np.linalg.norm(x[a["CA"]]-x[next(t.index for t in residues[i-1].atoms() if t.name=="CA")])*10) for i in (132,135,175,176,178)}
        common={"CA_distances_A":distances,"CA129_displacement_A":float(np.linalg.norm(x[a["CA"]]-start[a["CA"]])*10)}
        if r129.name=="PRO": return common
        d=x[a["OG1"]]; h=x[a["HG1"]]; o=x[b["O"]]; c=x[b["C"]]
        oo=float(np.linalg.norm(d-o)*10); ho=float(np.linalg.norm(h-o)*10)
        dha=angle(d-h,o-h); coa=angle(c-o,d-o)
        chi=float(np.degrees(calc_dihedral(*(Vector(*x[a[n]]) for n in ("N","CA","CB","OG1")))))
        return {**common,"OO_A":oo,"HO_A":ho,"DHA_deg":dha,"COA_deg":coa,"chi1_deg":chi,"geometry_pass":bool(2.5<=oo<=3.5 and ho<=2.6 and dha>=150 and coa>=90)}
    initial=geometry(start)
    # PDB rounding allows small differences; verify provenance geometrically.
    if reference is not None and (abs(initial["OO_A"]-reference["after"]["OG1_L176_O_A"])>.02 or abs((initial["chi1_deg"]-reference["after"]["chi1_deg"]+180)%360-180)>.5):
        raise ValueError("Archived endpoint mismatch")
    sim.minimizeEnergy(tolerance=20*unit.kilojoule_per_mole/unit.nanometer,maxIterations=50)
    sim.context.setVelocitiesToTemperature(300*unit.kelvin,args.seed)
    # 2 ps equilibration and 10 ps production; deliberately short feasibility pilot.
    sim.step(1000)
    frames=[]
    for step in range(0,5001,50):
        if step: sim.step(50)
        st=sim.context.getState(getPositions=True,getEnergy=True)
        xyz=np.asarray(st.getPositions(asNumpy=True).value_in_unit(unit.nanometer))
        energy=float(st.getPotentialEnergy().value_in_unit(unit.kilojoule_per_mole))
        if not np.isfinite(xyz).all() or not math.isfinite(energy): raise ValueError("Nonfinite trajectory")
        frames.append({"time_ps":step*.002,**geometry(xyz),"potential_kJ_mol":energy,"CA_displacement_RMS_A":float(np.sqrt(np.mean(np.sum((xyz[ca]-start[ca])**2,axis=1)))*10)})
    report={"scope":"Short restrained implicit-solvent MD feasibility pilot; not equilibrium occupancy or biological binding evidence","input_sha256":hashlib.sha256(source.read_bytes()).hexdigest(),"variant":r129.name,"source_run":47474112092 if args.angle==0 else 47474769517,"start_angle_label":args.angle,"seed":args.seed,"temperature_K":300,"step_ps":.002,"equilibration_ps":2,"production_ps":10,"sampling_ps":.1,"initial":initial,"frames":frames,"fraction_sampled_frames_passing":(sum(f["geometry_pass"] for f in frames)/len(frames) if r129.name=="THR" else None),"limitations":"C-alpha restraints centered on each archived minimized endpoint; no membrane, dimer or explicit solvent. Short correlated trajectories and two velocity seeds per starting structure cannot establish equilibrium occupancy or stability. Each variant uses its own minimized reference; no causal isolation of initial geometry."}
    Path("faah-md-pilot.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps(report))
if __name__=="__main__": main()
