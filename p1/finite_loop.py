"""Biot–Savart sensitivity of the confirmed PCB annular coil envelope.
Ideal equal-weight circular filaments, unit ampere-turn per coil; no PCB
circuit/trace topology, shielding or measured gain. Small isotropic target only.
"""
import argparse
import csv
import json
from pathlib import Path
import numpy as np

RX_MM=(70.,100.) # inner, outer diameter
TX_MM=(35.,50.)

def loop_h(points, diam_mm, z_mm=0., nrad=12, nphi=360):
    """H in A/m for 1 total ampere-turn in an ideal planar annulus."""
    p=np.atleast_2d(np.asarray(points,float))
    lo,hi=np.asarray(diam_mm)*.0005
    if lo<=0 or hi<lo or nrad<1 or nphi<16: raise ValueError("Invalid loop")
    radii=np.linspace(lo,hi,nrad)
    phi=(np.arange(nphi)+.5)*2*np.pi/nphi
    theta=2*np.pi/nphi
    result=np.zeros_like(p)
    for r in radii:
        source=np.c_[r*np.cos(phi),r*np.sin(phi),np.full(nphi,z_mm/1000)]
        dl=np.c_[-r*np.sin(phi),r*np.cos(phi),np.zeros(nphi)]*theta
        d=p[:,None,:]-source[None,:,:]
        norm=np.linalg.norm(d,axis=-1)
        if np.any(norm<1e-9): raise ValueError("Point on filament")
        result+=np.sum(np.cross(dl[None,:,:],d)/norm[:,:,None]**3,axis=1)/(4*np.pi*nrad)
    return result

def sensitivity(x_mm, z_mm, gap_mm=0., rx=RX_MM, tx=TX_MM):
    """Signed H_TX·H_RX for a small isotropic induced dipole.
    Coaxial TX plane z=0, RX plane z=gap; points on the x-z plane.
    """
    x=np.asarray(x_mm)
    if z_mm<=max(0,gap_mm): raise ValueError("Sample must be above both coil planes")
    p=np.c_[x/1000,np.zeros_like(x),np.full_like(x,z_mm,dtype=float)/1000]
    return np.sum(loop_h(p,tx)*loop_h(p,rx,gap_mm),axis=1)

def run(output, gap=0., heights=(5.,10.,20.)):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    output=Path(output);output.mkdir(parents=True,exist_ok=True)
    x=np.linspace(-80,80,321)
    traces=[sensitivity(x,z,gap) for z in heights]
    scale=max(np.max(abs(k)) for k in traces)
    summary=[]
    for z,k in zip(heights,traces):
        peak=np.argmax(abs(k)); centre=k[len(x)//2]
        summary.append({"sample_z_mm":z,"peak_abs_x_mm":float(abs(x[peak])),
                        "center_over_peak_abs":float(centre/np.max(abs(k))),
                        "peak_relative_to_global":float(np.max(abs(k))/scale),
                        "sign_change":bool(k.min()<0<k.max())})
    result={"rx_diameter_mm":{"inner":70,"outer":100},"tx_diameter_mm":{"inner":35,"outer":50},
            "coil_plane_gap_mm":gap,"assumption":"coaxial ideal equal-weight filaments; unknown physical turns; tiny isotropic target",
            "results":summary}
    (output/"finite_loop_summary.json").write_text(json.dumps(result,indent=2)+"\n")
    with (output/"finite_loop_profiles.csv").open("w",newline="") as h:
        w=csv.writer(h);w.writerow(["x_mm"]+[f"z_{z:g}mm_normalized_signed" for z in heights])
        w.writerows(np.c_[x,np.asarray(traces).T/scale])
    fig,axes=plt.subplots(2,2,figsize=(10,8),layout="constrained")
    for z,k in zip(heights,traces):
        axes[0,0].plot(x,k/scale,label=f"z={z:g} mm")
    axes[0,0].axhline(0,color="gray",lw=.6);axes[0,0].legend()
    axes[0,0].set(xlabel="x (mm)",ylabel="Normalized signed sensitivity",title="Line-scan sensitivity")
    xy=np.linspace(-65,65,181);xx,yy=np.meshgrid(xy,xy);r=np.hypot(xx,yy)
    for ax,z,k in zip(axes.flat[1:],heights,traces):
        rr=x[len(x)//2:]; kk=k[len(x)//2:]/scale
        img=np.interp(r,rr,kk,right=0)
        im=ax.imshow(img,extent=[xy[0],xy[-1],xy[0],xy[-1]],origin="lower",cmap="RdBu_r",vmin=-1,vmax=1)
        for d in (*TX_MM,*RX_MM):
            ax.add_patch(plt.Circle((0,0),d/2,fill=False,linestyle=":",color="black",alpha=.45))
        ax.set(title=f"z={z:g} mm above TX plane",xlabel="x (mm)",ylabel="y (mm)",aspect="equal")
    fig.colorbar(im,ax=list(axes.flat[1:]),shrink=.65,label="Signed sensitivity / global peak")
    fig.suptitle(f"PRISM-3D | ideal annular coils: TX 50/35 mm, RX 100/70 mm; gap {gap:g} mm")
    fig.savefig(output/"finite_loop_sensitivity.png",dpi=140)
    print(json.dumps(result,indent=2))
    return result

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--output",default="results")
    p.add_argument("--gap-mm",type=float,default=0)
    p.add_argument("--heights-mm",type=float,nargs=3,default=[5,10,20])
    a=p.parse_args()
    run(a.output,a.gap_mm,a.heights_mm)
