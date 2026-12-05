"""P1 offline scan planning and phasor reduction for simultaneous RP captures.

No Red Pitaya connection or output control. Input time and voltage in SI units.
"""
import argparse
import csv
from pathlib import Path
from collections import defaultdict

import numpy as np

FREQS = [672, 1600, 4000, 10000, 18900]
FIELDS = ["kind","specimen","pose_id","x_mm","y_mm","z_mm","frequency_hz","repeat","waveform"]

def plan(path, step, z, n, repeats, freqs, specimen, line):
    if step <= 0 or z <= 0 or n < 3 or n%2 != 1 or repeats < 2 or min(freqs)<=0:
        raise ValueError("Positive step/z/frequencies, odd n>=3, and >=2 repeats required")
    vals = np.arange(-(n//2), n//2+1)*step
    rows=[]
    # With fixed coils and a translated specimen, blanks can be acquired at each
    # pose to capture stage effects; repeat reference checks before/after scans.
    for kind in ("blank","sample"):
        for iy,y in enumerate([0.] if line else vals):
            for ix,x in enumerate(vals if iy%2==0 else vals[::-1]):
                pose=f"x{x:+.3f}_y{y:+.3f}_z{z:.3f}"
                for f in freqs:
                    for r in range(repeats):
                        filename=f"{kind}_{pose}_{f:g}Hz_{r+1}.csv"
                        rows.append(dict(kind=kind,specimen=specimen,pose_id=pose,x_mm=x,y_mm=y,
                                         z_mm=z,frequency_hz=f,repeat=r+1,waveform=filename))
    with Path(path).open("w",newline="") as h:
        w=csv.DictWriter(h,FIELDS); w.writeheader(); w.writerows(rows)
    return len(rows)

def phasor(t, v, f):
    t,v=np.asarray(t,float),np.asarray(v,float)
    if f<=0 or t.ndim!=1 or t.shape!=v.shape or len(t)<32 or not np.all(np.isfinite(t)) or not np.all(np.isfinite(v)):
        raise ValueError("Invalid waveform")
    dt=np.diff(t)
    if np.any(dt<=0) or max(dt)*f>1/16 or (t[-1]-t[0])*f<5:
        raise ValueError("Need increasing time, >=16 samples/cycle and >=5 cycles")
    w=2*np.pi*f*(t-t[0])
    a=np.column_stack([np.cos(w),-np.sin(w),np.ones_like(w)])
    coef=np.linalg.lstsq(a,v,rcond=None)[0]
    c=complex(*coef[:2])
    residual=np.sqrt(np.mean((v-a@coef)**2))
    return c, float(residual)

def response(t,shunt_v,rx_v,f,shunt_ohm):
    if not np.isfinite(shunt_ohm) or shunt_ohm<=0:
        raise ValueError("Calibrated positive shunt resistance needed")
    sh,e1=phasor(t,shunt_v,f); rx,e2=phasor(t,rx_v,f)
    if abs(sh)<=1e-9 or abs(sh)<=20*e1:
        raise ValueError("TX reference too weak relative to residual")
    return rx/(sh/shunt_ohm), abs(sh)/shunt_ohm, e1, e2

def reduce(manifest, waveform_dir, outfile, shunt_ohm):
    groups=defaultdict(lambda:{"blank":[],"sample":[]})
    with Path(manifest).open() as h:
        rows=list(csv.DictReader(h))
    if not rows: raise ValueError("Empty manifest")
    seen=set()
    for r in rows:
        key=(r["specimen"],r["pose_id"],float(r["x_mm"]),float(r["y_mm"]),float(r["z_mm"]),float(r["frequency_hz"]))
        identity=(key,r["kind"],r["repeat"])
        if identity in seen or r["kind"] not in ("blank","sample"): raise ValueError("Duplicate/invalid capture")
        seen.add(identity)
        d=np.genfromtxt(Path(waveform_dir)/r["waveform"],delimiter=",",names=True)
        h,i,e1,e2=response(d["time_s"],d["shunt_v"],d["rx_v"],key[-1],shunt_ohm)
        groups[key][r["kind"]].append((h,i,e1,e2))
    output=[]
    for key,g in groups.items():
        b,s=np.asarray(g["blank"]),np.asarray(g["sample"])
        if len(b)<2 or len(s)<2: raise ValueError(f"Missing repeat captures at {key}")
        h=s[:,0].mean()-b[:,0].mean()
        bn=np.std(b[:,0],ddof=1); sn=np.std(s[:,0],ddof=1)
        # Repeatability-based contrast; not instrument absolute SNR.
        se=np.hypot(bn/np.sqrt(len(b)),sn/np.sqrt(len(s)))
        output.append(dict(zip(["specimen","pose_id","x_mm","y_mm","z_mm","frequency_hz"],key))|
                      {"delta_real_ohm":h.real,"delta_imag_ohm":h.imag,"delta_abs_ohm":abs(h),
                       "blank_repeat_std_ohm":bn,"sample_repeat_std_ohm":sn,
                       "contrast_to_repeat_se":abs(h)/se if se>0 else "",
                       "sample_tx_peak_a":s[:,1].real.mean(),"sample_rx_residual_v_rms":s[:,3].real.mean()})
    with Path(outfile).open("w",newline="") as h:
        w=csv.DictWriter(h,list(output[0])); w.writeheader(); w.writerows(output)
    return len(output)

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    a=p.add_subparsers(dest="mode",required=True)
    b=a.add_parser("plan"); b.add_argument("--output",required=True); b.add_argument("--step-mm",type=float,required=True)
    b.add_argument("--z-mm",type=float,required=True); b.add_argument("--n",type=int,default=13)
    b.add_argument("--repeats",type=int,default=3);b.add_argument("--freqs",type=float,nargs="+",default=FREQS)
    b.add_argument("--specimen",required=True);b.add_argument("--grid",action="store_true")
    b=a.add_parser("reduce");b.add_argument("--manifest",required=True);b.add_argument("--waveforms",required=True)
    b.add_argument("--output",required=True);b.add_argument("--shunt-ohm",type=float,required=True)
    x=p.parse_args()
    if x.mode=="plan": print("Captures:",plan(x.output,x.step_mm,x.z_mm,x.n,x.repeats,x.freqs,x.specimen,not x.grid))
    else: print("Reduced poses/frequencies:",reduce(x.manifest,x.waveforms,x.output,x.shunt_ohm))
