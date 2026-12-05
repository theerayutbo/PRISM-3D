# PRISM-3D

**Polarizability-based Reconstruction and Identification through Spectral Measurements**

Research prototype for scanner-free electromagnetic geometry inference and material classification of metallic specimens using a Red Pitaya and inductive coils.

## Status: P0 synthetic feasibility (NOT a validated 3D scanner)

This repository starts with an analytic dipole forward model and nonnegative inversion. The phantom is five separated, nonmagnetic conducting spheres, not a connected irregular metal fragment. The model does not account for inter-sphere interactions, finite coil geometry, shielding, electronics, drift or realistic absolute noise. All results are synthetic. Material classification assumes known common sphere radius, homogeneous metal, candidate conductivities and calibrated phase. No unpublished measured data or specimen meshes are included.

## Reproduce

```bash
python -m pip install -r requirements.txt
python -m unittest discover -s tests
python prism3d.py --trials 5 --seed 42
python plot_results.py
```

## Research roadmap

1. P0: quantify spatial rank and material/size ambiguity with ideal dipole models.
2. P1: characterize existing coil dimensions, orientations, scanning poses and electronics; acquire calibrated complex V_RX/I_TX with STEMlab 125-14, current shunt, background subtraction and reference spheres. Retain raw observations before MPT fitting.
3. P2: finite-loop forward model and nonlinear eddy-current FEM with mesh convergence and validated reference spheres; evaluate sensitivity / SVD, regularization and independent geometry recovery for solids.
4. P3: validate 2D and 3D reconstructions with known shapes, then held-out real scrap using existing 3D scans only as evaluation ground truth. Report IoU, Chamfer distance, volume error, uncertainty, runtime and material F1.
5. P4: compare MPT-only vs spatial-only vs fused classification; split by physical specimen. No optical scan at inference.

## Results and limits

See `results/summary.json`, `results/trials.csv` and `RESEARCH.md`. A fixed 8 mm reconstruction grid is not an 8 mm demonstrated spatial resolution. A small residual does not prove correct geometry. Even ideal homogeneous sphere spectra can be ambiguous in conductivity and radius when absolute gain is unknown. More frequencies do not increase the spatial rank of this separable model. The eventual solid-metal inverse problem is nonlinear and requires further validation.

## Hardware designs

See [hardware/](hardware/) for the SMA coil breakout V1, Compact V2 and separate male/female PCBA variants, including KiCad source, Gerber/drill files, BOM/CPL, renders and fabrication notes. These are untested prototypes with DRC verification, not production-qualified hardware.

## Research references

- Dingley & Soleimani (2021), [Multi-Frequency Magnetic Induction Tomography System and Algorithm for Imaging Metallic Objects](https://doi.org/10.3390/s21113671).
- Ledger & Lionheart (2018), [Generalised magnetic polarizability tensors](https://doi.org/10.1002/mma.4809).
- [Conducting sphere dipole excitation factor](https://metodos-eletromagneticos.readthedocs.io/en/latest/content/fdem/inductive_sources/sphere/sphereFEM_dipole_response.html).
- [MPT-Calculator](https://github.com/MPT-Calculator/MPT-Calculator).
- [SimPEG](https://github.com/simpeg/simpeg).
- [MaRCoS](https://github.com/marcos-mri), for instrument control inspiration, not MIT reconstruction.

Research code; no hardware performance claims.
