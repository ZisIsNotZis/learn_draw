import unittest
from scripts.portrait_scores import anchors, resolve, report


class PortraitScores(unittest.TestCase):
    def test_anchors(self):
        complete = ['1111','111111','11111','11111','111111','111111']
        self.assertEqual(anchors(complete,'1011'), [5]*6)
        self.assertEqual(anchors(complete,'0100'), [3,5,4,4,5,5])
        self.assertEqual(anchors([s[:-1]+'0' for s in complete],'1011'), [3,4,3,3,4,4])
        for n in range(7):
            checks = ['1'*min(n,len(s))+'0'*max(0,len(s)-n) for s in complete]
            self.assertEqual(anchors(checks,'0000'), [min(n,4) if n>1 else 0]+
                             [max(0,min(n,len(s))-1) for s in complete[1:]])

    def test_disputed(self):
        self.assertEqual(resolve([5,3]), 'contested')
        self.assertEqual(resolve([5,3,None]), 'contested')
        self.assertEqual(resolve([5,3,2]), 3)
        self.assertEqual(resolve([4,5,1]), 4.5)
        self.assertEqual(resolve([5]), 'pending')

    def test_invalid(self):
        with self.assertRaises(ValueError):
            anchors(['1111']*6,'0000')
        with self.assertRaises(ValueError):
            report(['test r - - - - - - 0000']*2)
