
import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

# -----------------------------------------
# 1. PAGE CONFIGURATION
# -----------------------------------------

st.set_page_config(
    page_title="Wind Turbine Simulator",
    page_icon="🌬️",
    layout="wide"
)

# -----------------------------------------
# 2. WEBSITE HEADER
# -----------------------------------------

st.title("🌬️ Wind Turbine Performance Simulator")

st.markdown("""
### Interactive Wind Energy Analysis Platform

Calculate wind power, turbine power, rotor speed,
torque and aerodynamic performance.
""")

st.divider()

# -----------------------------------------
# 3. INPUT PARAMETERS
# -----------------------------------------

st.sidebar.header("⚙️ Turbine Parameters")

st.sidebar.subheader("Environmental Parameters")

V = st.sidebar.slider(
    "Wind Speed (m/s)",
    min_value=1.0,
    max_value=25.0,
    value=8.0,
    step=0.5
)

rho = st.sidebar.slider(
    "Air Density (kg/m³)",
    min_value=0.8,
    max_value=1.5,
    value=1.225,
    step=0.025
)

st.sidebar.subheader("Turbine Geometry")

R = st.sidebar.slider(
    "Rotor Radius (m)",
    min_value=0.5,
    max_value=10.0,
    value=2.0,
    step=0.5
)

st.sidebar.subheader("Operating Parameters")

Cp = st.sidebar.slider(
    "Power Coefficient (Cp)",
    min_value=0.05,
    max_value=0.593,
    value=0.35,
    step=0.01
)

TSR = st.sidebar.slider(
    "Tip Speed Ratio (TSR)",
    min_value=1.0,
    max_value=12.0,
    value=6.0,
    step=0.5
)

# -----------------------------------------
# 4. MATHEMATICAL CALCULATIONS
# -----------------------------------------

# Swept area
A = np.pi * R**2

# Available wind power
P_wind = 0.5 * rho * A * V**3

# Betz limit power
P_betz = 0.593 * P_wind

# Actual turbine power
P_turbine = Cp * P_wind

# Power extraction efficiency
efficiency = (P_turbine / P_wind) * 100

# Angular velocity
omega = TSR * V / R

# Rotor speed in RPM
RPM = omega * 60 / (2 * np.pi)

# Torque
Torque = P_turbine / omega

# Blade tip speed
tip_speed = TSR * V

# -----------------------------------------
# 5. PERFORMANCE DASHBOARD
# -----------------------------------------

st.header("📊 Turbine Performance Dashboard")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Swept Area",
    f"{A:.2f} m²"
)

col2.metric(
    "Available Wind Power",
    f"{P_wind:.2f} W"
)

col3.metric(
    "Turbine Output Power",
    f"{P_turbine:.2f} W"
)

col4, col5, col6 = st.columns(3)

col4.metric(
    "Betz Limit Power",
    f"{P_betz:.2f} W"
)

col5.metric(
    "Rotor Speed",
    f"{RPM:.2f} RPM"
)

col6.metric(
    "Shaft Torque",
    f"{Torque:.2f} Nm"
)

col7, col8, col9 = st.columns(3)

col7.metric(
    "Power Coefficient",
    f"{Cp:.3f}"
)

col8.metric(
    "Power Extraction",
    f"{efficiency:.2f}%"
)

col9.metric(
    "Blade Tip Speed",
    f"{tip_speed:.2f} m/s"
)

st.divider()

# -----------------------------------------
# 6. POWER CURVE
# -----------------------------------------

st.header("📈 Power vs Wind Speed")

wind_speeds = np.linspace(1, 25, 100)

power_curve = (
    0.5 * rho * A * wind_speeds**3 * Cp
)

betz_curve = (
    0.5 * rho * A * wind_speeds**3 * 0.593
)

fig1, ax1 = plt.subplots(figsize=(10, 5))

ax1.plot(
    wind_speeds,
    power_curve,
    label="Turbine Power",
    linewidth=2
)

ax1.plot(
    wind_speeds,
    betz_curve,
    linestyle="--",
    label="Betz Limit",
    linewidth=2
)

ax1.axvline(
    V,
    linestyle=":",
    label="Selected Wind Speed"
)

ax1.set_xlabel("Wind Speed (m/s)")
ax1.set_ylabel("Power (W)")
ax1.set_title("Wind Turbine Power Curve")

ax1.grid(True)
ax1.legend()

st.pyplot(fig1)

# -----------------------------------------
# 7. POWER COEFFICIENT COMPARISON
# -----------------------------------------

st.header("⚡ Power vs Power Coefficient")

cp_values = np.linspace(0.01, 0.593, 100)

cp_power = P_wind * cp_values

fig2, ax2 = plt.subplots(figsize=(10, 5))

ax2.plot(
    cp_values,
    cp_power,
    linewidth=2
)

ax2.axvline(
    Cp,
    linestyle="--",
    label="Selected Cp"
)

ax2.axvline(
    0.593,
    linestyle=":",
    label="Betz Limit"
)

ax2.set_xlabel("Power Coefficient (Cp)")
ax2.set_ylabel("Turbine Power (W)")
ax2.set_title("Power Coefficient vs Turbine Power")

ax2.grid(True)
ax2.legend()

st.pyplot(fig2)

# -----------------------------------------
# 8. TURBINE SUMMARY
# -----------------------------------------

st.divider()

st.header("📝 Turbine Design Summary")

results = {
    "Parameter": [
        "Wind Speed",
        "Air Density",
        "Rotor Radius",
        "Swept Area",
        "Power Coefficient",
        "Tip Speed Ratio",
        "Available Wind Power",
        "Betz Limit Power",
        "Turbine Power",
        "Rotor Speed",
        "Torque"
    ],

    "Value": [
        f"{V:.2f} m/s",
        f"{rho:.3f} kg/m³",
        f"{R:.2f} m",
        f"{A:.2f} m²",
        f"{Cp:.3f}",
        f"{TSR:.2f}",
        f"{P_wind:.2f} W",
        f"{P_betz:.2f} W",
        f"{P_turbine:.2f} W",
        f"{RPM:.2f} RPM",
        f"{Torque:.2f} Nm"
    ]
}

st.table(results)

# -----------------------------------------
# 9. ENGINEERING NOTE
# -----------------------------------------

st.info("""
Engineering Note:

This simulator uses a simplified aerodynamic model.

The Betz limit represents the theoretical maximum
power coefficient of an ideal wind turbine.

Actual turbine performance depends on blade geometry,
tip speed ratio, aerodynamic losses, mechanical losses
and operating conditions.
""")

# -----------------------------------------
# 10. FOOTER
# -----------------------------------------

st.divider()

st.caption(
    "Wind Turbine Performance Simulator | "
    "Engineering Project | Version 1.0"
)
