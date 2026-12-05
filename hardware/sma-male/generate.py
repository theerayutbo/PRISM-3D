#!/usr/bin/python3
import pcbnew as p
from pathlib import Path
import os
base=Path(os.environ.get('KICAD_FOOTPRINT_DIR','/usr/share/kicad/footprints'))
out=Path(__file__).resolve().parent
b=p.BOARD()
b.SetCopperLayerCount(2)
b.GetDesignSettings().SetBoardThickness(p.FromMM(1.6))
def pt(x,y):return p.VECTOR2I(p.FromMM(100+x),p.FromMM(100+y))
def net(name):
 n=p.NETINFO_ITEM(b,name);b.Add(n);return n
sig,gnd=net('COIL_START'),net('COIL_RETURN')
def fp(lib,name,ref,val,x,y,back=False):
 f=p.FootprintLoad(str((out if lib=='PRISM' else base)/(lib+'.pretty')),name)
 f.SetFPID(p.LIB_ID(lib,name));f.SetReference(ref);f.SetValue(val);f.SetPosition(pt(x,y))
 b.Add(f)
 if back:f.Flip(pt(x,y),p.FLIP_DIRECTION_TOP_BOTTOM)
 for pad in f.Pads():pad.SetNet(sig if pad.GetNumber()=='1' else gnd)
 f.Value().SetVisible(False)
 return f
j1=fp('PRISM','SMA_Amphenol_901-9895-RFX_Vertical','J1','Amphenol 901-9895-RFX',5.0,5)
j2=fp('TerminalBlock','TerminalBlock_Xinya_XY308-2.54-2P_1x02_P2.54mm_Horizontal','J2','XY308-2.54-2P',11.2,5,True)
for f in (j1,j2):
 print(f.GetReference(),f.GetLayerName(),f.GetOrientationDegrees(),[(a.GetNumber(),p.ToMM(a.GetPosition().x)-100,p.ToMM(a.GetPosition().y)-100) for a in f.Pads()])
def track(points,layer,n,width=.5):
 for a,c in zip(points,points[1:]):
  t=p.PCB_TRACK(b);t.SetStart(pt(*a));t.SetEnd(pt(*c));t.SetLayer(layer);t.SetWidth(p.FromMM(width));t.SetNet(n);b.Add(t)
track([(5.0,5),(11.2,5)],p.F_Cu,sig)
track([(2.46,2.46),(7.54,2.46),(7.54,7.54),(2.46,7.54),(2.46,2.46)],p.B_Cu,gnd)
track([(7.54,7.54),(13.74,7.54),(13.74,5)],p.B_Cu,gnd)
def line(a,c):
 s=p.PCB_SHAPE();s.SetShape(p.SHAPE_T_SEGMENT);s.SetStart(pt(*a));s.SetEnd(pt(*c));s.SetLayer(p.Edge_Cuts);s.SetWidth(p.FromMM(.05));b.Add(s)
for a,c in zip([(0,0),(17,0),(17,10),(0,10)],[(17,0),(17,10),(0,10),(0,0)]):line(a,c)
def silk(txt,x,y,l,size=.8):
 t=p.PCB_TEXT(b);t.SetText(txt);t.SetPosition(pt(x,y));t.SetLayer(l);t.SetTextSize(p.VECTOR2I(p.FromMM(size),p.FromMM(size)));t.SetTextThickness(p.FromMM(.12));t.SetMirrored(l==p.B_SilkS);b.Add(t)
j1.Reference().SetPosition(pt(10.2,1.3))
j2.Reference().SetPosition(pt(8.1,.75))
silk('PRISM',13,3,p.F_SilkS,1.1);silk('MALE',13,6.8,p.F_SilkS,.8)
silk('SIG',11.2,9.15,p.B_SilkS)
silk('GND',13.74,9.15,p.B_SilkS)
p.SaveBoard(str(out/'PRISM_SMA_Male.kicad_pcb'),b)
