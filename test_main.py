import math

from ode import euler, rk4


def test_rk4_beats_euler():
    f = lambda x, y: y
    assert abs(rk4(f, 0, 1, 0.1, 10) - math.e) < 1e-5 < abs(euler(f, 0, 1, 0.1, 10) - math.e)
