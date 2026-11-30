"""Rigid-body C-alpha superposition of explicitly matched coordinate pairs.
Requires NumPy. No automatic residue correspondence is inferred.
"""
import numpy as np

def superpose(reference, mobile):
    p, q = np.asarray(reference, dtype=float), np.asarray(mobile, dtype=float)
    if p.shape != q.shape or p.ndim != 2 or p.shape[1] != 3 or len(p) < 3:
        raise ValueError("Expected at least three explicitly matched coordinate pairs")
    if not np.isfinite(p).all() or not np.isfinite(q).all():
        raise ValueError("Coordinates must be finite")
    pc, qc = p.mean(axis=0), q.mean(axis=0)
    x, y = p-pc, q-qc
    if min(np.linalg.matrix_rank(x), np.linalg.matrix_rank(y)) < 2:
        raise ValueError("Collinear coordinates do not define a unique rotation")
    u, _, vt = np.linalg.svd(y.T @ x)
    correction = np.eye(3)
    correction[-1,-1] = -1 if np.linalg.det(u @ vt) < 0 else 1
    rotation = u @ correction @ vt
    translation = pc - qc @ rotation
    fitted = q @ rotation + translation
    residuals = np.linalg.norm(p-fitted, axis=1)
    return {"rmsd_angstrom":float(np.sqrt(np.mean(residuals**2))),
            "matched_atoms":len(p), "rotation":rotation.tolist(),
            "translation":translation.tolist(), "residuals_angstrom":residuals.tolist(),
            "rotation_determinant":float(np.linalg.det(rotation))}
