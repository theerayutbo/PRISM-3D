#!/usr/bin/python3
# KiCad pcbnew generator for PRISM-3D passive two-pin coil adapter.
import pcbnew as p
from pathlib import Path
import os
base = Path(os.environ.get('KICAD_FOOTPRINT_DIR','/usr/share/kicad/footprints'))
out = Path(__file__).resolve().parent
b = p.BOARD()
b.SetCopperLayerCount(2)
b.GetDesignSettings().SetBoardThickness(p.FromMM(1.6))
def pt(x,y): return p.VECTOR2I(p.FromMM(x+100),p.FromMM(y+100))
def net(name):
    n=p.NETINFO_ITEM(b,name); b.Add(n); return n
sig=net('COIL_START')
gnd=net('COIL_RETURN')
def fp(lib,name,ref,value,x,y):
    f=p.FootprintLoad(str(base/(lib+'.pretty')),name)
    f.SetFPID(p.LIB_ID(lib,name))
    f.SetReference(ref); f.SetValue(value); f.SetPosition(pt(x,y))
    b.Add(f)
    for pad in f.Pads():
        pad.SetNet(sig if pad.GetNumber()=='1' else gnd)
    f.Value().SetVisible(False)
    return f
j1=fp('Connector_Coaxial','SMA_Amphenol_132134_Vertical','J1','Amphenol 132134',5.5,7.5)
j2=fp('TerminalBlock','TerminalBlock_MaiXu_MX126-5.0-02P_1x02_P5.00mm','J2','MX126-5.0-02P',15,7.5)
def track(points,layer,n,width=.6):
    for a,c in zip(points,points[1:]):
        t=p.PCB_TRACK(b); t.SetStart(pt(*a));t.SetEnd(pt(*c));t.SetLayer(layer);t.SetWidth(p.FromMM(width));t.SetNet(n);b.Add(t)
track([(5.5,7.5),(15,7.5)],p.F_Cu,sig)
track([(2.96,4.96),(8.04,4.96),(8.04,10.04),(2.96,10.04),(2.96,4.96)],p.B_Cu,gnd)
track([(8.04,10.04),(18,10.04),(20,8.04),(20,7.5)],p.B_Cu,gnd)
def line(a,c):
    s=p.PCB_SHAPE();s.SetShape(p.SHAPE_T_SEGMENT);s.SetStart(pt(*a));s.SetEnd(pt(*c));s.SetLayer(p.Edge_Cuts);s.SetWidth(p.FromMM(.05));b.Add(s)
for a,c in zip([(0,0),(24,0),(24,15),(0,15)],[(24,0),(24,15),(0,15),(0,0)]):line(a,c)
def silk(txt,x,y,size=.85):
    t=p.PCB_TEXT(b);t.SetText(txt);t.SetPosition(pt(x,y));t.SetLayer(p.F_SilkS);t.SetTextSize(p.VECTOR2I(p.FromMM(size),p.FromMM(size)));t.SetTextThickness(p.FromMM(.14));b.Add(t)
silk('PRISM-3D  SMA v1',12,1.5,1)
silk('SIG',15,13)
silk('GND',20,13)
j1.Reference().SetPosition(pt(5.5,13.2)); j2.Reference().SetPosition(pt(17.5,2.75))
p.SaveBoard(str(out/'PRISM_SMA_Terminal.kicad_pcb'),b)
