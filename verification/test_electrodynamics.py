"""候補規約の下での記号計算。本文の規約を指定するものではない。"""

import unittest

import sympy as sp


class Electrodynamics(unittest.TestCase):
    def test_vacuum_hodge(self):
        c, impedance = sp.symbols("c Z_0", positive=True)
        epsilon, mu = 1 / (c * impedance), impedance / c
        electric = sp.Matrix(sp.symbols("E_x E_y E_z"))
        magnetic = sp.Matrix(sp.symbols("B_x B_y B_z"))
        # 座標は t,x,y,z。基底の順は dt∧dx,...,dy∧dz,dz∧dx,dx∧dy。
        basis = [(0, 1), (0, 2), (0, 3), (2, 3), (3, 1), (1, 2)]
        wedge = sp.Matrix([[sp.LeviCivita(*a, *b) for b in basis] for a in basis])
        field = (-electric).col_join(magnetic)
        excitation = (magnetic / mu).col_join(epsilon * electric)
        for sign in (1, -1):
            inverse = (sign * sp.diag(-c**2, 1, 1, 1)).inv()
            gram = sp.Matrix([
                [inverse.extract(a, b).det() for b in basis] for a in basis
            ])
            for orientation in (1, -1):
                with self.subTest(sign=sign, orientation=orientation):
                    # α∧⋆β = ⟨α,β⟩vol を基底の各組について解く。
                    star = wedge.inv() * gram * (orientation * c)
                    self.assertEqual(star * star, -sp.eye(6))
                    self.assertEqual(star * field / impedance, orientation * excitation)

    def test_moving_charge(self):
        # 時間に依存しない点電荷。電流のFourier変換を直接微分する。
        t, q, scale = sp.symbols("t q s", real=True)
        r = sp.Matrix([sp.Function(axis)(t) for axis in "xyz"])
        v = r.diff(t)
        k = sp.Matrix(sp.symbols("k_x k_y k_z", real=True))
        rho = q * sp.exp(-sp.I * scale * k.dot(r))
        current = rho * v
        self.assertEqual(sp.simplify(rho.diff(t) + sp.I * scale * k.dot(current)), 0)

        dipole = q * r
        quadrupole = q * r * r.T
        moment = q * r.cross(v) / 2
        self.assertEqual(current.subs(scale, 0), dipole.diff(t))
        first = current.diff(scale).subs(scale, 0)
        expected = -sp.I * quadrupole.diff(t) * k / 2 + sp.I * k.cross(moment)
        self.assertEqual((first - expected).expand(), sp.zeros(3, 1))

        # トレースを除いたときに欠ける縦成分を検査する。
        traceless = quadrupole - sp.eye(3) * quadrupole.trace() / 3
        truncated = -sp.I * traceless.diff(t) * k / 2 + sp.I * k.cross(moment)
        residual = -sp.I * k * quadrupole.trace().diff(t) / 6
        self.assertEqual((first - truncated - residual).expand(), sp.zeros(3, 1))


if __name__ == "__main__":
    unittest.main()
