#!/usr/bin/env python3
"""Pilot restrained relaxation of human FAAH P129/T129; not a delta-delta-G calculation."""
import io,json,hashlib,random,math,sys
from pathlib import Path
from urllib.request import urlopen
import numpy as np
import openmm as mm
from openmm import app,unit
from pdbfixer import PDBFixer
ROOT=Path(__file__).parent
def main():
    archive=json.loads((ROOT/"faah-p129-structure-result-2026-12-05.json").read_text())
    src=next(s for s in archive["results"] if s["source"]=="human_predicted")
    with urlopen(src["url"],timeout=90) as r: raw=r.read()
    assert hashlib.sha256(raw).hexdigest()==src["sha256"]
    platform=mm.Platform.getPlatformByName("CPU")
    platform.setPropertyDefaultValue("Threads","2")
    ff=app.ForceField("amber14-all.xml","implicit/gbn2.xml")
    output=[]
    target=float(sys.argv[1])
    if target not in (-180,-60,10,60): raise ValueError("Unexpected start angle")
    for variant in ("THR",):
        random.seed(324420); np.random.seed(324420)
        fixer=PDBFixer(pdbxfile=io.StringIO(raw.decode()),platform=platform)
        if variant=="THR": fixer.applyMutations(["PRO-129-THR"],"A")
        fixer.findMissingResidues()
        if fixer.missingResidues: raise ValueError("Unexpected missing residues")
        fixer.findMissingAtoms()
        fixer.addMissingAtoms(seed=324420)
        fixer.addMissingHydrogens(7.0)
        residues=list(fixer.topology.residues())
        assert len(residues)==579
        r129=next(r for r in residues if r.chain.id=="A" and r.id=="129")
        r176=next(r for r in residues if r.chain.id=="A" and r.id=="176")
        assert r129.name==variant and r176.name=="LEU"
        atoms=list(fixer.topology.atoms())
        start=np.asarray(fixer.positions.value_in_unit(unit.nanometer))
        from Bio.PDB.vectors import Vector,calc_dihedral
        a={a.name:a.index for a in r129.atoms()}
        def chi(x): return float(np.degrees(calc_dihedral(*(Vector(*x[a[n]]) for n in ("N","CA","CB","OG1")))))
        def wrap(t): return (t+180)%360-180
        pivot=start[a["CB"]].copy(); axis=pivot-start[a["CA"]]; axis/=np.linalg.norm(axis)
        moving=[a[n] for n in ("OG1","CG2","HG1","HG21","HG22","HG23")]
        # Rotate both branches and their attached hydrogens together, preserving chirality and bond lengths.
        original=start.copy()
        for sign in (1,-1):
            theta=np.radians(sign*wrap(target-chi(original)))
            v=original[moving]-pivot
            start=original.copy()
            start[moving]=pivot+v*np.cos(theta)+np.cross(axis,v)*np.sin(theta)+np.outer(v@axis,axis)*(1-np.cos(theta))
            if abs(wrap(chi(start)-target))<1e-5: break
        else: raise ValueError("Start torsion mismatch")
        system=ff.createSystem(fixer.topology,nonbondedMethod=app.CutoffNonPeriodic,nonbondedCutoff=1.6*unit.nanometer,constraints=None)
        restraint=mm.CustomExternalForce("0.5*k*((x-x0)^2+(y-y0)^2+(z-z0)^2)")
        restraint.addGlobalParameter("k",1000.0)
        for p in ("x0","y0","z0"): restraint.addPerParticleParameter(p)
        ca=[a.index for a in atoms if a.name=="CA"]
        for i in ca: restraint.addParticle(i,start[i].tolist())
        system.addForce(restraint)
        integ=mm.VerletIntegrator(.001*unit.picoseconds)
        sim=app.Simulation(fixer.topology,system,integ,platform)
        sim.context.setPositions(start*unit.nanometer)
        def snapshot():
            state=sim.context.getState(getPositions=True,getEnergy=True)
            xyz=np.asarray(state.getPositions(asNumpy=True).value_in_unit(unit.nanometer))
            E=float(state.getPotentialEnergy().value_in_unit(unit.kilojoule_per_mole))
            if not np.isfinite(xyz).all() or not math.isfinite(E): raise ValueError("Nonfinite state")
            a={a.name:a.index for a in r129.atoms()}
            b={a.name:a.index for a in r176.atoms()}
            d=lambda i,j:float(np.linalg.norm(xyz[i]-xyz[j])*10)
            side=[i for name,i in a.items() if name in ("CB","CG","CD","OG1","CG2")]
            out={"potential_kJ_mol":E,"CA_displacement_RMS_A":float(np.sqrt(np.mean(np.sum((xyz[ca]-start[ca])**2,axis=1)))*10),"sidechain_min_to_L176_O_A":min(d(i,b["O"]) for i in side)}
            if variant=="THR":
                out["OG1_L176_O_A"]=d(a["OG1"],b["O"])
                from openmm.app import element
                from Bio.PDB.vectors import Vector,calc_dihedral
                out["chi1_deg"]=float(np.degrees(calc_dihedral(*(Vector(*xyz[a[n]]) for n in ("N","CA","CB","OG1")))))
            forces=sim.context.getState(getForces=True).getForces(asNumpy=True).value_in_unit(unit.kilojoule_per_mole/unit.nanometer)
            out["force_component_RMS_kJ_mol_nm"]=float(np.sqrt(np.mean(np.asarray(forces)**2)))
            if variant=="THR":
                h=xyz[a["HG1"]]; donor=xyz[a["OG1"]]; accept=xyz[b["O"]]
                u=donor-h; v=accept-h
                out["HG1_L176_O_A"]=d(a["HG1"],b["O"])
                out["DHA_deg"]=float(np.degrees(np.arccos(np.clip(np.dot(u,v)/np.linalg.norm(u)/np.linalg.norm(v),-1,1))))
            return out
        before=snapshot()
        sim.minimizeEnergy(tolerance=20*unit.kilojoule_per_mole/unit.nanometer,maxIterations=150)
        after=snapshot()
        state=sim.context.getState(getPositions=True)
        with open("FAAH-"+variant+"-129-"+str(int(target))+"-relaxed.pdb","w") as f: app.PDBFile.writeFile(fixer.topology,state.getPositions(),f,keepIds=True)
        output.append({"target_start_deg":target,"variant":variant,"atoms":len(atoms),"before":before,"after":after})
        del sim,integ,system
    report={"scope":"Multistart restrained minimization of predicted human FAAH THR129 monomer; not thermodynamic stability or mutation free energy","source_sha256":src["sha256"],"forcefield":["amber14-all.xml","implicit/gbn2.xml"],"pH":7.0,"CA_restraint_k_kJ_mol_nm2":1000,"cutoff_nm":1.6,"max_iterations":150,"limitations":"One common PDBFixer template rotated to specified start angle; deterministic initialization is attempted but not guaranteed; no membrane, dimer, explicit solvent, equilibration or unfolded reference. Different composition means absolute total energies cannot be subtracted as mutation stability. No convergence guarantee from iteration cap. Protonation/hydrogen placement may vary; versions logged by workflow.","results":output}
    Path("faah-multistart-result.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps(report,indent=2))
if __name__=="__main__": main()
