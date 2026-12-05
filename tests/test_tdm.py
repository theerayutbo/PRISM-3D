import csv
import tempfile
import unittest
from pathlib import Path
import numpy as np
from p1.tdm import address, make_plan, PILOT

class TestTDM(unittest.TestCase):
    def test_channel_addresses(self):
        self.assertEqual([address(i) for i in range(1,7)],
                         [(0,0,0),(0,0,1),(0,1,0),(0,1,1),(1,0,0),(1,0,1)])
        with self.assertRaises(ValueError): address(7)

    def test_pilot(self):
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/"plan.csv"
            self.assertEqual(make_plan(path,PILOT),120)
            with path.open() as h: rows=list(csv.DictReader(h))
            self.assertEqual(len({r["waveform"] for r in rows}),120)
            self.assertEqual({r["kind"] for r in rows},{"blank","sample"})
            for r in rows:
                self.assertEqual(tuple(int(r[k]) for k in ("a2","a1","a0")),address(int(r["rx"])))

    def test_full_3tx(self):
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/"plan.csv"
            self.assertEqual(make_plan(path,np.geomspace(100,100000,30),("X","Y","Z"),3),3240)
            with path.open() as h: rows=list(csv.DictReader(h))
            self.assertEqual(len({(r["frequency_hz"],r["tx"],r["rx"]) for r in rows}),540)

    def test_invalid(self):
        with tempfile.TemporaryDirectory() as d:
            for freqs,tx in [([0],("X",)),([100,100],("X",)),([100],("X","X")),([100],("D",))]:
                with self.assertRaises(ValueError): make_plan(Path(d)/"x.csv",freqs,tx)
