# Projectile motion in a rotating reference frame

[![Build / numerical checks](https://github.com/Lukazzz-RZ/Coriolis-projectile-simulation/actions/workflows/tests.yml/badge.svg)](https://github.com/Lukazzz-RZ/Coriolis-projectile-simulation/actions/workflows/tests.yml)

**Numerical integration of classical mechanics with linear drag and Earth's rotation.**

This project compares a projectile trajectory in a rotating frame with a reference trajectory including gravity and linear drag only.

![Comparison of trajectories](figures/Comparations.png)

## Physical model

In the simplified rotating frame, the equation of motion is

$$\dot{\mathbf v}=\mathbf g-\gamma\mathbf v-2\boldsymbol\Omega\times\mathbf v-\boldsymbol\Omega\times(\boldsymbol\Omega\times\mathbf r).$$

Here the angular velocity depends on latitude, and the drag is proportional to velocity. The code uses a fixed-step, velocity-first Euler update.

## Numerical results

![Horizontal deviation over time](figures/HorizontalDesv%20vs%20time.png)

The rotation terms introduce a lateral displacement relative to the reference trajectory. The horizontal projection makes the effect easier to distinguish.

![Horizontal projection](figures/XY%20view.png)

## Run the simulation

```bash
python -m pip install -r requirements.txt
python coriolis_projectile.py --dt 0.1 --latitude 60 --output results
```

This exports three English-labelled plots and the corresponding rotating/reference coordinates and horizontal deviations in `trajectory.csv`. Omit `--output` to display the figures interactively. Change `--dt` and `--latitude` from the command line; advanced settings such as drag and initial conditions are in `SimulationConfig`. The historical plots above are preserved for context.

## Numerical limitations

This is an illustrative mechanics model, not a precision trajectory solver. Gravity is constant, drag is linear, ground crossing is detected at a discrete timestep, and the reference trajectory is evaluated over the rotating trajectory's time grid rather than at its own interpolated impact time. Quantitative comparisons should be checked for timestep convergence.

[Source code](coriolis_projectile.py)

## Verification

Run `python -m unittest discover -s tests -v`. The numerical tests check known analytical cases and are configured to run in [GitHub Actions](.github/workflows/tests.yml). They do not reproduce all historical figures.
