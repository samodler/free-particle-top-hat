from quadrature import trapezoid
import cmath, math

def test_constant():
    for n in [1,2,4,8]:
        result = trapezoid(lambda x: 1, 0, 1, n)
        assert  result== 1.0, f"n = {n}, expected 1.0, got {result}"

def test_x_squared():
    for n, val in [(1, 0.5), (2, 0.375), (4, 0.34375), (8, 0.3359375)]:
        result = trapezoid(lambda x: x * x, 0, 1, n)
        assert  result == val, f"n = {n}, expected {val}, got {result}"

def test_complex_exponential():
    lower, upper = 0, math.pi / 2

    for n in [4, 8, 16]:
        h = (upper - lower) / n

        result = trapezoid(lambda x: cmath.exp(1j*x), lower, upper, n)
        err_actual = abs(result - (1+1j))
        err_expected = math.sqrt(2) * (h**2) / 12

        assert 0.9 * err_expected <= err_actual <= 1.1 * err_expected, f"n = {n}, result = {result},actual error = {err_actual},  expected error = {err_expected}, ratio = {err_actual / err_expected}"


test_constant()
test_x_squared()
test_complex_exponential()

print('all tests passed')
