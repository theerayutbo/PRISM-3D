import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path
data=np.load("results/example.npz")
points=data["voxels_m"]*1000
truth=data["truth_centres_m"]*1000
configs=["one_face_30f","three_faces_30f","six_faces_1f","six_faces_30f"]
fig=plt.figure(figsize=(12,8),layout="constrained")
for i,c in enumerate(configs,1):
    ax=fig.add_subplot(2,2,i,projection="3d")
    x=data[c]; selected=x>=.35
    ax.scatter(*truth.T,s=90,facecolors="none",edgecolors="#222222",label="True sphere centres")
    ax.scatter(*points[selected].T,c=x[selected],s=45,cmap="plasma",label="Recovered voxels",vmin=0,vmax=1.2)
    ax.set(title=c.replace("_"," "),xlabel="x (mm)",ylabel="y (mm)",zlabel="z (mm)",xlim=(-24,24),ylim=(-24,24),zlim=(-24,24))
    ax.legend(fontsize=7,loc="upper left")
fig.suptitle("PRISM-3D | synthetic copper sphere phantom, trial 0")
fig.savefig("results/reconstruction.png",dpi=150)
