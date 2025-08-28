import numpy as np

def sphere_function(x):
    """
    Função Sphere.
    f(x) = sum(x_i^2)
    """
    return np.sum(x**2)

def ackley_function(x):
    """
    Função Ackley.
    f(x) = -a * exp(-b * sqrt(1/n * sum(x_i^2))) - exp(1/n * sum(cos(c * x_i))) + a + exp(1)
    Parâmetros comuns: a = 20, b = 0.2, c = 2 * PI.
    """
    a = 20
    b = 0.2
    c = 2 * np.pi
    n = len(x)

    sum_sq_x = np.sum(x**2)
    sum_cos_cx = np.sum(np.cos(c * x))

    term1 = -a * np.exp(-b * np.sqrt(sum_sq_x / n))
    term2 = -np.exp(sum_cos_cx / n)

    return term1 + term2 + a + np.exp(1)


