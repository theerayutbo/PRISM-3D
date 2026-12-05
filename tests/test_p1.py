import unittest
import tempfile
from pathlib import Path
import csv
import numpy as np
from p1.scan import phasor,response,plan,reduce

class TestP1(unittest.TestCase):
    def test_complex_ratio(self):
        f=672; t=np.arange(2000)/100000
        sh=.2+.03j; wanted=.004-.02j
        rx=wanted*sh
        w=np.exp(2j*np.pi*f*t)
        h,i,_,_=response(t,np.real(sh*w)+.03,np.real(rx*w)-.002,f,1.)
        self.assertAlmostEqual(h.real,wanted.real,places=10)
        self.assertAlmostEqual(h.imag,wanted.imag,places=10)
    def test_short_capture(self):
        with self.assertRaises(ValueError): phasor(np.arange(64)/100000,np.ones(64),100)
    def test_manifest_and_reduction(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d); manifest=p/"manifest.csv"
            self.assertEqual(plan(manifest,2,4,3,2,[1000],"sphere",True),12)
            t=np.arange(1000)/100000; carrier=np.exp(2j*np.pi*1000*t)
            with manifest.open() as f: rows=list(csv.DictReader(f))
            for r in rows:
                sh=.1; h=.002+1j*.001+(0.003-0.002j if r["kind"]=="sample" else 0)
                np.savetxt(p/r["waveform"],np.c_[t,np.real(sh*carrier),np.real(h*sh*carrier)],
                           delimiter=",",header="time_s,shunt_v,rx_v",comments="")
            self.assertEqual(reduce(manifest,p,p/"out.csv",1),3)
            with (p/"out.csv").open() as f: result=list(csv.DictReader(f))
            for r in result:
                self.assertAlmostEqual(float(r["delta_real_ohm"]),.003)
                self.assertAlmostEqual(float(r["delta_imag_ohm"]),-.002)
