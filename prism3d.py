"""PRISM-3D P0: synthetic, isolated-sphere magnetic induction tomography.

SI units; exp(+i omega t) convention. Not a validated solid-scrap FEM model.
"""
import argparse
import csv
import json
from pathlib import Path

import numpy as np
from scipy.optimize import nnls

MU0 = 4e-7 * np.pi
MATERIALS = {"Brass": 16e6, "Aluminium": 35e6, "Copper": 58e6}
FREQUENCIES = np.geomspace(100, 100_000, 30)
RADIUS = 0.002
PITCH = 0.008
GRID = np.arange(-3, 4) * PITCH
VOXELS = np.array(np.meshgrid(GRID, GRID, GRID, indexing="ij")).reshape(3, -1).T
# Five separated sphere centres, not a connected metal fragment.
PHANTOM = np.array([[-2,-1,-1], [-1,1,0], [0,0,2], [1,-1,1], [2,1,-2]]) * PITCH
COIL_MOMENT_PER_AMP = 20 * np.pi * 0.002**2

def excitation(f, sigma, radius=RADIUS):
    """Nonmagnetic conducting sphere excitation factor, Wait dipole solution."""
    a = radius * np.sqrt(1j * 2*np.pi * np.asarray(f) * MU0 * sigma)
    return -1.5 * (1 - 3/(a*np.tanh(a)) + 3/a**2)

def poses(faces):
    """Coaxial TX/RX small-loop idealization, sequential raster on selected faces."""
    positions, axes = [], []
    for axis, sign in faces:
        tangential = [i for i in range(3) if i != axis]
        for u in GRID:
            for v in GRID:
                p = np.zeros(3)
                p[axis] = sign * 0.036
                p[tangential] = [u,v]
                n = np.zeros(3)
                n[axis] = -sign
                positions.append(p)
                axes.append(n)
    return np.array(positions), np.array(axes)

def fields(points, coil_positions, axes):
    """Magnetic H field per unit current of point magnetic dipoles."""
    r = points[None,:,:] - coil_positions[:,None,:]
    d = np.linalg.norm(r, axis=-1)
    if np.any(d == 0):
        raise ValueError("Coil overlaps model point")
    rh = r/d[:,:,None]
    dot = np.sum(rh * axes[:,None,:], axis=-1)
    return COIL_MOMENT_PER_AMP * (3*rh*dot[:,:,None]-axes[:,None,:])/(4*np.pi*d[:,:,None]**3)

def kernel(points, pos, axes):
    h = fields(points, pos, axes)
    # Reciprocity, identical ideal TX/RX spatial fields.
    return np.sum(h*h, axis=-1)

def spectrum(material, radius=RADIUS):
    volume = 4*np.pi*radius**3/3
    return -1j * 2*np.pi * FREQUENCIES * MU0 * volume * excitation(FREQUENCIES, MATERIALS[material], radius)

def fit(y, k, fids):
    """Fit one unknown homogeneous material and nonnegative occupancy weights.

    Each frequency is weighted by measured RMS (relative-noise assumption).
    Spectral projection is a sufficient statistic for a given material within
    the separable dipole model.
    """
    scale = np.maximum(np.sqrt(np.mean(abs(y)**2, axis=0)), 1e-30)
    yw = y / scale
    norm_k = np.max(k)
    kn = k/norm_k
    candidates = []
    for material in MATERIALS:
        s = spectrum(material)[fids] / scale
        power = np.vdot(s,s).real
        q = np.real(yw @ s.conj()) / power / norm_k
        x, _ = nnls(kn, q, maxiter=3000)
        pred = (k @ x)[:,None]*s[None,:]
        residual = float(np.linalg.norm(yw-pred)/np.linalg.norm(yw))
        candidates.append((residual, material, x))
    candidates.sort(key=lambda t: t[0])
    return candidates

def evaluate(x, truth):
    selected = x >= 0.35  # fixed occupancy threshold; not tuned to the phantom
    truth_mask = np.zeros(len(VOXELS), bool)
    for p in truth:
        truth_mask[np.argmin(np.linalg.norm(VOXELS-p,axis=1))] = True
    intersection = np.count_nonzero(selected & truth_mask)
    union = np.count_nonzero(selected | truth_mask)
    return {"iou": intersection/union if union else 0,
            "detected": int(np.count_nonzero(selected)),
            "true_positive": int(intersection)}

def run(output, trials=5, seed=42):
    output = Path(output); output.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(seed)
    configs = {
        "one_face_30f": ([(2,1)], np.arange(30)),
        "three_faces_30f": ([(0,1),(1,1),(2,1)], np.arange(30)),
        "six_faces_1f": ([(a,s) for a in range(3) for s in [-1,1]], np.array([15])),
        "six_faces_30f": ([(a,s) for a in range(3) for s in [-1,1]], np.arange(30))}
    rows, example, ranks = [], {}, {}
    points_by_trial = {(mat,t): PHANTOM+rng.normal(0,0.00025,PHANTOM.shape)
                       for mat in MATERIALS for t in range(trials)}
    for cfg,(faces,fids) in configs.items():
        pos, axes = poses(faces)
        k = kernel(VOXELS,pos,axes)
        sv = np.linalg.svd(k/np.max(k),compute_uv=False)
        ranks[cfg] = {"spatial_measurements": len(pos), "frequencies":len(fids),
                      "numerical_spatial_rank_1e-3":int(np.sum(sv > sv[0]*1e-3))}
        for material in MATERIALS:
            for t in range(trials):
                # Sub-grid perturbation and independent Gaussian noise.
                actual_points = points_by_trial[material,t]
                clean = kernel(actual_points,pos,axes).sum(axis=1)[:,None]*spectrum(material)[fids]
                rms = np.sqrt(np.mean(abs(clean)**2,axis=0))
                noise = .01*rms*(rng.normal(size=clean.shape)+1j*rng.normal(size=clean.shape))/np.sqrt(2)
                y = clean+noise
                fitlist = fit(y,k,fids)
                residual,pred,x = fitlist[0]
                rows.append({"config":cfg,"material":material,"trial":t,"predicted":pred,
                             "correct":int(pred==material),"residual":residual,**evaluate(x,PHANTOM)})
                if material=="Copper" and t==0:
                    example[cfg] = x
    summary = {}
    for cfg in configs:
        batch = [r for r in rows if r["config"]==cfg]
        summary[cfg] = {**ranks[cfg],"material_accuracy":float(np.mean([r["correct"] for r in batch])),
                        "mean_voxel_iou":float(np.mean([r["iou"] for r in batch])),
                        "mean_relative_residual":float(np.mean([r["residual"] for r in batch]))}
    # Identifiability check: radius and conductivity can compensate exactly
    # in the spectral shape if absolute gain is unknown.
    a = RADIUS
    b = a*np.sqrt(MATERIALS["Copper"]/MATERIALS["Brass"])
    s1 = spectrum("Copper",a); s2 = spectrum("Brass",b)
    shape_error = float(np.linalg.norm(s1/np.linalg.norm(s1)-s2/np.linalg.norm(s2)))
    result = {"model":"isolated sphere dipoles; synthetic only","seed":seed,"trials_per_material":trials,
              "noise_relative_rms":0.01,"position_jitter_m":0.00025,
              "grid_pitch_m":PITCH,"candidate_radius_m":RADIUS,"summary":summary,
              "radius_conductivity_ambiguity":{"copper_radius_m":a,"brass_radius_m":b,
              "normalized_spectral_difference":shape_error}}
    (output/"summary.json").write_text(json.dumps(result,indent=2)+"\n")
    with (output/"trials.csv").open("w",newline="") as fh:
        w=csv.DictWriter(fh,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    np.savez(output/"example.npz",voxels_m=VOXELS,truth_centres_m=PHANTOM,**example)
    print(json.dumps(result,indent=2))
    return result

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",default="results")
    parser.add_argument("--trials",type=int,default=5)
    parser.add_argument("--seed",type=int,default=42)
    args=parser.parse_args()
    if args.trials<1: parser.error("--trials must be positive")
    run(args.output,args.trials,args.seed)
