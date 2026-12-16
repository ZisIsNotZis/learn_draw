"""Exercise scanline vertex, hidden gap and triangulation cases."""
import unittest
from sections import section


class Sections(unittest.TestCase):
    def test_shared_diagonal_is_not_a_gap(self):
        a, b, c, d = (0, 0), (10, 0), (10, 10), (0, 10)
        self.assertEqual(section([[a,b,c], [a,c,d]], 5), [(0,10)])

    def test_aperture_and_vertex(self):
        u = [(0,0),(10,0),(10,10),(7,10),(7,4),(3,4),(3,10),(0,10)]
        self.assertEqual(section([u], 3), [(0,10)])
        self.assertEqual(section([u], 4), [(0,3),(7,10)])
        self.assertEqual(section([u], 10), [])


if __name__ == '__main__':
    unittest.main()
