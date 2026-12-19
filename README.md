# WINDCORE — Wind Turbine Performance Simulator

An interactive Streamlit dashboard for exploring the aerodynamic performance and operating behaviour of a simplified horizontal-axis wind turbine.

> **Project status:** Educational engineering simulation. The application uses user-defined inputs and analytical equations; it is not connected to a physical turbine, weather station, or SCADA system.

## Overview

WINDCORE lets users change key operating and design parameters and observe their effect on estimated turbine performance.

### Features

- Interactive controls for wind speed, air density, rotor radius, blade count, power coefficient (`Cp`), and tip-speed ratio (TSR).
- Estimates of available wind power, Betz-limit power, turbine output, rotor speed, shaft torque, and blade-tip speed.
- Animated conceptual rotor illustration linked to calculated rotor speed.
- Power and rotor-speed performance curves.
- Parametric exploration of `Cp` and TSR.
- Downloadable CSV files for parameter sweeps and design summaries.
- A model-notes section explaining the governing equations and assumptions.

## Engineering model

The dashboard uses the following steady-state relationships:

| Quantity | Equation |
|---|---|
| Rotor swept area | \(A = \\pi R^2\) |
| Available wind power | \(P_{wind} = \\frac{1}{2}\\rho A V^3\) |
| Betz-limit power | \(P_{Betz} = 0.593 P_{wind}\) |
| Estimated turbine power | \(P_t = C_p P_{wind}\) |
| Angular velocity | \(\\omega = \\frac{\\lambda V}{R}\) |
| Rotor speed | \(RPM = \\frac{60\\omega}{2\\pi}\) |
| Shaft torque | \(T = \\frac{P_t}{\\omega}\) |

Here, \(\\rho\) is air density, \(R\) is rotor radius, \(V\) is wind speed, and \(\\lambda\) is tip-speed ratio. The power coefficient is limited to the theoretical Betz value of approximately 0.593.

## Run locally

### 1. Clone the repository

```bash
git clone https://github.com/koushikborthakur04-hub/wind-turbine-simulator.git
cd wind-turbine-simulator
```

### 2. Install dependencies

```bash
pip install streamlit numpy pandas plotly
```

### 3. Launch the dashboard

```bash
streamlit run app.py
```

## Project structure

```text
wind-turbine-simulator/
├── app.py
└── README.md
```

## Assumptions and limitations

This is a simplified educational model. It assumes steady, uniform wind; constant air density; and a user-selected constant power coefficient. It does not currently include blade-element momentum analysis, turbulence, wake effects, pitch or yaw control, drivetrain and generator losses, structural loads, or certified turbine power-curve behaviour.

Results are intended for learning and concept exploration—not for certified turbine design, safety-critical engineering, or operational decisions.

## Technology stack

- Python
- Streamlit
- NumPy
- Pandas
- Plotly

## Author

**Koushik Moni Borthakur**  
M.Tech student, Thermal and Fluid Engineering  
Indian Institute of Technology Guwahati

GitHub: [@koushikborthakur04-hub](https://github.com/koushikborthakur04-hub)

---

If you find this project useful, feel free to explore the code, raise an issue, or suggest an improvement.
