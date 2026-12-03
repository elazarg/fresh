"""Numerically check the positivity criterion and the matched-energy mechanism."""

import numpy as np


A = 1 / 16
B = 1.0


def base_density(radius):
    log_term = np.log1p(radius**2)
    return np.exp(-A * log_term**2 - B * log_term)


def cumulative_trapezoid(values, grid):
    steps = np.diff(grid)
    trapezoids = (values[..., 1:] + values[..., :-1]) * steps / 2
    zeros = np.zeros((*values.shape[:-1], 1))
    return np.concatenate((zeros, np.cumsum(trapezoids, axis=-1)), axis=-1)


def base_mass(grid):
    radius = np.exp(grid)
    return cumulative_trapezoid(4 * np.pi * radius**3 * base_density(radius), grid)


def check_base_positivity():
    grid = np.linspace(-12, 12, 80_001)
    radius = np.exp(grid)
    mass = base_mass(grid)
    log_term = np.log1p(radius**2)
    fraction = radius**2 / (1 + radius**2)
    slope = 2 * fraction * (B + 2 * A * log_term)
    slope_derivative = 2 * (1 - fraction) + 4 * A * fraction / (B + 2 * A * log_term)
    mask = grid >= -3
    log_mass_derivative = 4 * np.pi * radius[mask]**3 * base_density(radius[mask]) / mass[mask]
    convexity_margin = log_mass_derivative - (1 - slope[mask] + slope_derivative[mask])
    assert np.all(convexity_margin > 0)
    assert np.all((1 - slope + slope_derivative)[radius >= 16] < 0)


def perturbation_checks(cutoff, n_grid):
    u = np.linspace(-15, 15, n_grid)
    shift = np.exp(u)
    radius = cutoff + shift
    mass_grid = np.linspace(-20, 16, n_grid)
    mass = np.interp(np.log(radius), mass_grid, base_mass(mass_grid))
    basis = np.stack([
        4 * np.pi * radius**2 * np.exp(-u**2) * np.sin(2 * np.pi * n * u)
        for n in (1, 2, 3)
    ])
    enclosed = cumulative_trapezoid(basis, u)
    energy = shift / radius**2
    pressure = shift / radius**5
    constraints = np.stack([
        np.trapezoid(enclosed * mass * weight, u, axis=-1)
        for weight in (energy, pressure)
    ])
    row_norms = np.linalg.norm(constraints, axis=1)
    assert np.all(row_norms > 0)
    _, _, right = np.linalg.svd(constraints / row_norms[:, None], full_matrices=True)
    direction = right[-1]
    candidate = direction @ enclosed
    norm = np.sqrt(np.trapezoid(candidate**2 * energy, u))
    candidate /= norm
    coefficients = direction / norm

    assert abs(np.trapezoid(candidate**2 * energy, u) - 1) < 1e-10
    pressure_norm = np.trapezoid(candidate**2 * pressure, u)
    assert 0 < pressure_norm < cutoff**-3
    for weight in (energy, pressure):
        integrand = candidate * mass * weight
        assert abs(np.trapezoid(integrand, u)) < 1e-8 * np.trapezoid(abs(integrand), u)

    # Check the independent density-times-mass versions by integration by parts.
    dmass_du = coefficients @ basis
    core_offset = np.trapezoid(dmass_du / radius, u)
    assert abs(core_offset) < 1e-7 * np.trapezoid(abs(dmass_du / radius), u)
    equivalent_energy = 2 * np.trapezoid(candidate * dmass_du / radius, u)
    equivalent_pressure = 0.5 * np.trapezoid(candidate * dmass_du / radius**4, u)
    assert abs(equivalent_energy - 1) < 1e-4
    assert abs(equivalent_pressure / pressure_norm - 1) < 1e-4
    return pressure_norm


if __name__ == "__main__":
    check_base_positivity()
    coarse = [perturbation_checks(cutoff, 40_001) for cutoff in (16, 64)]
    fine = [perturbation_checks(cutoff, 80_001) for cutoff in (16, 64)]
    assert np.allclose(coarse, fine, rtol=5e-3, atol=0)
    assert fine[0] > 64**-3 > fine[1]
    print(f"Normalised pressure coefficients: {fine[0]:.8g}, {fine[1]:.8g}.")
    print("The sampled convexity, potential-offset, and matched-energy identities passed.")
