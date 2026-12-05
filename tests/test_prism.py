import unittest
import numpy as np
import prism3d as p

class TestModel(unittest.TestCase):
    def test_sphere_low_high_frequency(self):
        s = p.excitation(np.array([1.,1e9]), 58e6)
        self.assertLess(abs(s[0]), 0.01)
        self.assertLess(abs(s[-1]+1.5), 0.02)

    def test_rank_and_kernel(self):
        pos, ax = p.poses([(2,1)])
        k = p.kernel(p.VOXELS,pos,ax)
        self.assertEqual(k.shape,(49,343))
        self.assertTrue(np.all(np.isfinite(k)))
        self.assertTrue(np.all(k>=0))

    def test_clean_material_recovery(self):
        pos,ax=p.poses([(a,s) for a in range(3) for s in [-1,1]])
        k=p.kernel(p.VOXELS,pos,ax)
        y=p.kernel(p.PHANTOM,pos,ax).sum(axis=1)[:,None]*p.spectrum("Copper")
        result=p.fit(y,k,np.arange(30))[0]
        self.assertEqual(result[1],"Copper")
        self.assertLess(result[0],1e-8)
        self.assertGreater(p.evaluate(result[2],p.PHANTOM)["iou"],.8)

    def test_radius_conductivity_ambiguity(self):
        r = p.RADIUS*np.sqrt(p.MATERIALS["Copper"]/p.MATERIALS["Brass"])
        a,b=p.spectrum("Copper"),p.spectrum("Brass",r)
        np.testing.assert_allclose(a/np.linalg.norm(a),b/np.linalg.norm(b),atol=1e-12)

if __name__=="__main__": unittest.main()
