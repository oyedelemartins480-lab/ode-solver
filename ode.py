"""Solve dy/dx = f(x, y) numerically and compare with the exact answer."""
import math


def euler(f, x, y, h, steps):
    for _ in range(steps):
        y += h * f(x, y)
        x += h
    return y


def rk4(f, x, y, h, steps):
    for _ in range(steps):
        k1 = f(x, y)
        k2 = f(x + h / 2, y + h * k1 / 2)
        k3 = f(x + h / 2, y + h * k2 / 2)
        k4 = f(x + h, y + h * k3)
        y += h * (k1 + 2 * k2 + 2 * k3 + k4) / 6
        x += h
    return y


if __name__ == "__main__":
    growth = lambda x, y: y
    print(f"exact  {math.e:.6f}")
    print(f"Euler  {euler(growth, 0, 1, 0.1, 10):.6f}")
    print(f"RK4    {rk4(growth, 0, 1, 0.1, 10):.6f}")
