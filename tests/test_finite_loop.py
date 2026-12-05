import unittest
import numpy as np
from p1.finite_loop import loop_h, sensitivity

class TestFiniteLoop(unittest.TestCase):
    def test_axis(self):
        radius=.025
        z=.01
        h=loop_h([[0.,0.,z]],(50,50))[0]
        expected=radius**2/(2*(radius**2+z**2)**1.5)
        np.testing.assert_allclose(h,[0,0,expected],atol=1e-9)
    def test_symmetry(self):
        out=sensitivity([-20.,0.,20.],10.)
        self.assertAlmostEqual(out[0],out[2],places=9)
    def test_invalid_gap(self):
        with self.assertRaises(ValueError): sensitivity([0.],5.,10.)
