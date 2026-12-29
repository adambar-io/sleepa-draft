"""python -m unittest discover tests   (standard library only, no network)"""
import os, sys, unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from build_pool import check_pool


def pool(n, pts):
    return {'players': {str(i): ({'pts': {'ppr': 50}} if i < pts else {}) for i in range(n)}}


class CheckPool(unittest.TestCase):
    def test_normal_day(self):
        self.assertEqual(check_pool(pool(826, 516), pool(820, 510)), [])

    def test_first_build(self):
        self.assertEqual(check_pool(None, pool(800, 500)), [])

    def test_dec_3_rollover_is_refused(self):  # 826 players with 516 projections became 405 with none
        self.assertEqual(len(check_pool(pool(826, 516), pool(405, 0))), 3)

    def test_shrink_alone_is_refused(self):
        self.assertEqual(len(check_pool(pool(1000, 310), pool(600, 310))), 1)

    def test_recovering_from_a_pool_without_projections(self):
        self.assertEqual(check_pool(pool(407, 0), pool(850, 520)), [])


if __name__ == '__main__':
    unittest.main()
