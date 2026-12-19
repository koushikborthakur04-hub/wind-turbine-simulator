import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
from datetime import datetime

# ============================================================
# WINDCORE | Wind Turbine Performance & Digital Twin Dashboard
# Educational steady-state model — not live SCADA telemetry.
# ============================================================

st.set_page_config(
    page_title="WINDCORE | Turbine Intelligence",
    page_icon="🌬️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------- Theme ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Manrope:wght@400;500;600;700;800&display=swap');
:root { --bg:#08111d; --panel:#101d2b; --panel2:#142436; --line:#24384b; --muted:#8ca1b5; --text:#e8f0f7; --cyan:#47d7e8; --green:#65e6ad; --amber:#f4bd62; }
html, body, [class*="css"] { font-family:'Manrope',sans-serif; }
.stApp { background:radial-gradient(ellipse at 70% 0%, #13283a 0%, #08111d 48%); color:var(--text); }
[data-testid="stHeader"] { background:transparent; }
[data-testid="stSidebar"] { background:#0b1724; border-right:1px solid #203347; }
[data-testid="stSidebar"] * { color:var(--text); }
.block-container { padding-top:1.7rem; padding-bottom:2.5rem; max-width:1500px; }
h1,h2,h3 { color:#f1f7fb !important; letter-spacing:-.035em; }
p, label, .stMarkdown { color:#c5d3df; }
.eyebrow { color:var(--cyan); font:500 11px 'DM Mono',monospace; letter-spacing:.18em; text-transform:uppercase; }
.hero { background:linear-gradient(115deg,rgba(20,42,60,.96),rgba(13,29,44,.88)); border:1px solid #29445a; border-radius:18px; padding:25px 28px; margin-bottom:20px; position:relative; overflow:hidden; }
.hero:after { content:''; position:absolute; width:280px; height:280px; border:1px solid rgba(71,215,232,.13); border-radius:50%; right:-70px; top:-150px; box-shadow:0 0 0 28px rgba(71,215,232,.025),0 0 0 58px rgba(71,215,232,.02); }
.hero h1 { font-size:clamp(27px,3vw,42px); margin:5px 0 6px; }
.hero p { margin:0; color:#9eb2c4; max-width:720px; }
.status-pill { display:inline-flex; align-items:center; gap:8px; padding:7px 11px; border-radius:30px; border:1px solid #285b50; background:#102c2b; color:#82e9bd; font:11px 'DM Mono',monospace; letter-spacing:.08em; }
.status-dot { width:7px;height:7px;border-radius:50%;background:#65e6ad;box-shadow:0 0 10px #65e6ad; }
.metric-card { background:linear-gradient(145deg,#142638,#0f1c2a); border:1px solid #263d52; border-radius:14px; padding:16px 17px; min-height:112px; }
.metric-label { color:#91a8bb; font:11px 'DM Mono',monospace; text-transform:uppercase; letter-spacing:.09em; }
.metric-value { color:#f1f7fb; font-size:clamp(21px,2.1vw,29px); font-weight:800; margin-top:8px; letter-spacing:-.04em; }
.metric-unit { color:#9cb1c2; font-size:12px; font-weight:500; margin-left:4px; }
.metric-foot { color:#62dcb0; font-size:11px; margin-top:3px; }
.panel { background:rgba(16,29,43,.88); border:1px solid #263d52; border-radius:16px; padding:18px 20px; }
.panel-title { color:#eaf3f9; font-weight:700; font-size:16px; margin-bottom:3px; }
.panel-sub { color:#8fa5b8; font-size:11px; margin-bottom:14px; }
.section-kicker { color:var(--cyan); font:11px 'DM Mono',monospace; letter-spacing:.14em; text-transform:uppercase; margin:5px 0 10px; }
.small-note { color:#8298ab; font-size:11px; }
div[data-testid="stMetric"] { background:#122335; border:1px solid #294157; border-radius:12px; padding:12px 14px; }
div[data-testid="stMetricLabel"] { color:#9bb0c2; }
div[data-testid="stMetricValue"] { color:#f1f7fb; }
.stTabs [data-baseweb="tab-list"] { gap:8px; border-bottom:1px solid #294157; }
.stTabs [data-baseweb="tab"] { background:#102031; border-radius:8px 8px 0 0; padding:10px 16px; color:#a9bdce; }
.stTabs [aria-selected="true"] { background:#173247 !important; color:#58dce9 !important; }
.stButton button, .stDownloadButton button { border-radius:9px; border:1px solid #367184; background:#15394a; color:#eafaff; font-weight:700; }
.stButton button:hover, .stDownloadButton button:hover { border-color:#5be2ed; background:#1b4b5d; color:white; }
div[data-testid="stSlider"] [role="slider"] { background:#47d7e8; }
hr { border-color:#24384b; }
footer { visibility:hidden; }
.turbine-wrap { background:radial-gradient(circle at 50% 47%,#1c3d50 0%,#102538 42%,#0e1d2b 74%); border:1px solid #29465c; border-radius:16px; min-height:300px; display:flex; align-items:center; justify-content:center; overflow:hidden; }
.turbine-svg { width:100%; max-width:390px; height:auto; }
.rotor { transform-origin:200px 96px; }
@keyframes spin { to { transform:rotate(360deg); } }
.turbine-caption { color:#91a8ba; font:10px 'DM Mono',monospace; letter-spacing:.1em; text-align:center; padding:0 0 14px; }
div[data-testid="stDataFrame"] { border:1px solid #294157; border-radius:10px; }
</style>
""", unsafe_allow_html=True)

# ---------- Helpers ----------
def metric_card(label, value, unit="", foot=""):
    st.markdown(
        f'<div class="metric-card"><div class="metric-label">{label}</div>'
        f'<div class="metric-value">{value}<span class="metric-unit">{unit}</span></div>'
        f'<div class="metric-foot">{foot}</div></div>',
        unsafe_allow_html=True,
    )

def chart_layout(fig, height=330):
    fig.update_layout(
        height=height, paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Manrope", color="#a9bdce", size=11),
        margin=dict(l=12,r=12,t=28,b=12),
        legend=dict(orientation="h", y=1.12, x=0, bgcolor="rgba(0,0,0,0)"),
        xaxis=dict(gridcolor="#24384b", zerolinecolor="#24384b", linecolor="#31485c"),
        yaxis=dict(gridcolor="#24384b", zerolinecolor="#24384b", linecolor="#31485c"),
        hoverlabel=dict(bgcolor="#102438", bordercolor="#3a6178", font_color="#eff8fc"),
    )
    return fig

# ---------- Sidebar controls ----------
with st.sidebar:
    st.markdown('<div class="eyebrow">WINDCORE / CONTROL ROOM</div>', unsafe_allow_html=True)
    st.markdown("## Turbine configuration")
    st.caption("Adjust the operating point to update the digital model.")
    page = st.radio("Workspace", ["Operations overview", "Performance analysis", "Design explorer", "Model notes"], label_visibility="collapsed")
    st.markdown("---")
    st.markdown('<div class="section-kicker">01 / Environment</div>', unsafe_allow_html=True)
    wind_speed = st.slider("Wind speed · m/s", 0.0, 25.0, 8.0, 0.5)
    air_density = st.slider("Air density · kg/m³", 0.80, 1.50, 1.225, 0.025)
    st.markdown('<div class="section-kicker">02 / Rotor geometry</div>', unsafe_allow_html=True)
    rotor_radius = st.slider("Rotor radius · m", 0.5, 10.0, 2.0, 0.5)
    blade_count = st.select_slider("Number of blades", options=[2, 3, 4, 5], value=3)
    st.markdown('<div class="section-kicker">03 / Aerodynamics</div>', unsafe_allow_html=True)
    cp = st.slider("Power coefficient · Cp", 0.05, 0.593, 0.35, 0.005)
    tsr = st.slider("Tip-speed ratio · TSR", 1.0, 12.0, 6.0, 0.5)
    st.markdown("---")
    st.markdown('<div class="small-note">MODEL STATUS · STEADY-STATE ESTIMATE<br>All values are calculated from the selected inputs.</div>', unsafe_allow_html=True)

# ---------- Engineering model ----------
swept_area = np.pi * rotor_radius**2
wind_power = 0.5 * air_density * swept_area * wind_speed**3
betz_power = 0.593 * wind_power
turbine_power = cp * wind_power
extraction_efficiency = cp / 0.593 * 100
omega = tsr * wind_speed / rotor_radius
rpm = omega * 60 / (2 * np.pi)
rotor_animation_duration = min(max(60.0 / rpm, 0.35), 12.0) if rpm > 0 else None
rotor_style = f"animation:spin {rotor_animation_duration:.3f}s linear infinite;" if rotor_animation_duration is not None else "animation:none;"
torque = turbine_power / omega if omega > 0 else 0.0
tip_speed = tsr * wind_speed
power_kw = turbine_power / 1000
operating_state = "GENERATING" if wind_speed >= 3.0 else "LOW WIND"
state_color = "#65e6ad" if operating_state == "GENERATING" else "#f4bd62"

# ---------- Header ----------
st.markdown(
    '<div class="hero"><div class="eyebrow">RENEWABLE ENERGY / PERFORMANCE INTELLIGENCE</div>'
    '<h1>Wind Turbine Digital Twin</h1>'
    '<p>An interactive engineering workspace for aerodynamic performance, rotor behaviour and energy conversion.</p>'
    '<div style="margin-top:16px"><span class="status-pill"><span class="status-dot"></span> MODEL ONLINE · INPUT-DRIVEN SIMULATION</span></div></div>',
    unsafe_allow_html=True,
)

# ---------- Operations overview ----------
if page == "Operations overview":
    st.markdown('<div class="eyebrow">01 / LIVE MODEL SNAPSHOT</div>', unsafe_allow_html=True)
    st.markdown("### Operational overview")
    st.caption("Calculated operating point · values refresh when a control-room input changes.")
    c1,c2,c3,c4 = st.columns(4)
    with c1: metric_card("Turbine output", f"{power_kw:.3f}", "kW", "Aerodynamic shaft power")
    with c2: metric_card("Rotor speed", f"{rpm:.1f}", "RPM", f"Angular speed {omega:.2f} rad/s")
    with c3: metric_card("Shaft torque", f"{torque:.1f}", "N·m", "Power divided by angular speed")
    with c4: metric_card("Power coefficient", f"{cp:.3f}", "", f"{extraction_efficiency:.1f}% of Betz limit")

    st.markdown("")
    left,right = st.columns([1.05,1.45], gap="large")
    with left:
        st.markdown('<div class="panel"><div class="panel-title">Turbine assembly</div><div class="panel-sub">SCHEMATIC ROTOR VISUALIZATION · NOT TO SCALE</div></div>', unsafe_allow_html=True)
        turbine_svg = f"""
        <div class="turbine-wrap"><svg class="turbine-svg" viewBox="0 0 400 330" xmlns="http://www.w3.org/2000/svg">
        <defs><linearGradient id="tower" x1="0" x2="1"><stop stop-color="#54768c"/><stop offset=".5" stop-color="#d5e5eb"/><stop offset="1" stop-color="#45677d"/></linearGradient>
        <linearGradient id="blade" x1="0" x2="1"><stop stop-color="#e9f4f7"/><stop offset="1" stop-color="#5d8298"/></linearGradient></defs>
        <circle cx="200" cy="96" r="83" fill="none" stroke="#3b7184" stroke-dasharray="3 7" opacity=".55"/>
        <path d="M190 105 L165 310 L235 310 L210 105Z" fill="url(#tower)" opacity=".95"/>
        <path d="M200 108 L200 310" stroke="#eff8fb" stroke-opacity=".35" stroke-width="2"/>
        <g class="rotor" style="{rotor_style}"><circle cx="200" cy="96" r="12" fill="#dcebf0" stroke="#47d7e8" stroke-width="3"/>
        <path d="M198 86 Q184 42 197 8 Q204 -1 207 13 L205 87Z" fill="url(#blade)" stroke="#c4dce5"/>
        <path d="M210 98 Q252 80 284 101 Q293 108 279 113 L211 106Z" fill="url(#blade)" stroke="#c4dce5"/>
        <path d="M194 105 Q181 148 151 169 Q139 176 142 161 L190 99Z" fill="url(#blade)" stroke="#c4dce5"/>
        </g><rect x="187" y="304" width="26" height="8" rx="2" fill="#47d7e8"/>
        <path d="M115 312 H285" stroke="#5c8298" stroke-width="4" stroke-linecap="round"/>
        <g fill="#72dbe5" font-family="monospace" font-size="9"><text x="18" y="28">ROTOR Ø {2*rotor_radius:.1f} m</text><text x="18" y="44">BLADES {blade_count}</text><text x="286" y="28">RPM {rpm:.0f}</text><text x="286" y="44">TSR {tsr:.1f}</text></g>
        <path d="M24 235 Q55 218 84 235 T144 235" stroke="#47d7e8" stroke-width="1.5" fill="none" opacity=".45"/>
        <path d="M252 235 Q282 218 311 235 T372 235" stroke="#47d7e8" stroke-width="1.5" fill="none" opacity=".45"/>
        </svg></div><div class="turbine-caption">CONCEPTUAL DIGITAL TWIN · ROTOR ANIMATION SCALED TO CALCULATED RPM</div>
        """
        st.markdown(turbine_svg, unsafe_allow_html=True)
        st.markdown(f'<div class="small-note" style="text-align:center">OPERATING STATE: <span style="color:{state_color};font-weight:700">{operating_state}</span></div>', unsafe_allow_html=True)
    with right:
        st.markdown('<div class="panel"><div class="panel-title">Energy conversion</div><div class="panel-sub">POWER AVAILABLE IN THE WIND VS. EXTRACTED POWER</div></div>', unsafe_allow_html=True)
        fig = go.Figure()
        fig.add_trace(go.Bar(x=["Available wind","Betz limit","Turbine output"], y=[wind_power,betz_power,turbine_power], marker_color=["#35536a","#e9b85e","#47d7e8"], text=[f"{wind_power:.1f} W",f"{betz_power:.1f} W",f"{turbine_power:.1f} W"], textposition="outside"))
        fig.update_layout(showlegend=False, yaxis_title="Power (W)", xaxis_title="", bargap=.48)
        st.plotly_chart(chart_layout(fig,310), use_container_width=True, config={"displayModeBar":False})
        st.markdown(f'<div class="small-note">Swept area: <b>{swept_area:.2f} m²</b> &nbsp;·&nbsp; Blade-tip speed: <b>{tip_speed:.2f} m/s</b></div>', unsafe_allow_html=True)

    st.markdown("")
    a,b,c = st.columns(3)
    with a: metric_card("Wind power density", f"{0.5*air_density*wind_speed**3:.1f}", "W/m²", "Kinetic power per swept area")
    with b: metric_card("Betz-limit output", f"{betz_power/1000:.3f}", "kW", "Ideal theoretical upper bound")
    with c: metric_card("Rotor tip speed", f"{tip_speed:.1f}", "m/s", "TSR × wind speed")

# ---------- Performance analysis ----------
elif page == "Performance analysis":
    st.markdown('<div class="eyebrow">02 / PERFORMANCE CURVES</div>', unsafe_allow_html=True)
    st.markdown("### Aerodynamic performance analysis")
    st.caption("Explore how the selected rotor and aerodynamic coefficients influence power and rotational behaviour.")
    wind_range = np.linspace(1,25,120)
    p_curve = 0.5*air_density*swept_area*wind_range**3*cp
    b_curve = 0.5*air_density*swept_area*wind_range**3*0.593
    rpm_curve = (tsr*wind_range/rotor_radius)*60/(2*np.pi)
    t1,t2 = st.tabs(["Power curve","Rotor speed"])
    with t1:
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=wind_range,y=p_curve,mode="lines",name="Turbine output",line=dict(color="#47d7e8",width=3),fill="tozeroy",fillcolor="rgba(71,215,232,.08)"))
        fig.add_trace(go.Scatter(x=wind_range,y=b_curve,mode="lines",name="Betz limit",line=dict(color="#f4bd62",width=2,dash="dash")))
        fig.add_vline(x=wind_speed,line_dash="dot",line_color="#65e6ad",annotation_text="Selected wind",annotation_position="top")
        fig.update_layout(xaxis_title="Wind speed (m/s)",yaxis_title="Power (W)")
        st.plotly_chart(chart_layout(fig,390),use_container_width=True)
    with t2:
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=wind_range,y=rpm_curve,mode="lines",name="Rotor speed",line=dict(color="#65e6ad",width=3)))
        fig.add_vline(x=wind_speed,line_dash="dot",line_color="#47d7e8",annotation_text="Selected wind",annotation_position="top")
        fig.update_layout(xaxis_title="Wind speed (m/s)",yaxis_title="Rotor speed (RPM)")
        st.plotly_chart(chart_layout(fig,390),use_container_width=True)
    st.markdown("#### Current operating point")
    d1,d2,d3,d4 = st.columns(4)
    with d1: st.metric("Wind speed",f"{wind_speed:.1f} m/s")
    with d2: st.metric("Power output",f"{turbine_power:.2f} W")
    with d3: st.metric("Rotor speed",f"{rpm:.1f} RPM")
    with d4: st.metric("Torque",f"{torque:.2f} N·m")
    st.info("The curves use the cubic wind-power relationship with constant air density, rotor geometry and Cp. Real turbine power curves also include control limits, drivetrain losses and cut-in / rated / cut-out behaviour.")

# ---------- Design explorer ----------
elif page == "Design explorer":
    st.markdown('<div class="eyebrow">03 / PARAMETRIC DESIGN</div>', unsafe_allow_html=True)
    st.markdown("### Design explorer")
    st.caption("Compare aerodynamic output across candidate Cp and TSR values while holding the selected wind and rotor geometry constant.")
    cp_values = np.linspace(.05,.593,100)
    cp_power = wind_power*cp_values
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=cp_values,y=cp_power,mode="lines",name="Power vs Cp",line=dict(color="#47d7e8",width=3)))
    fig.add_vline(x=cp,line_dash="dot",line_color="#65e6ad",annotation_text=f"Selected Cp {cp:.3f}")
    fig.add_vline(x=.593,line_dash="dash",line_color="#f4bd62",annotation_text="Betz limit")
    fig.update_layout(xaxis_title="Power coefficient, Cp",yaxis_title="Turbine power (W)")
    st.plotly_chart(chart_layout(fig,350),use_container_width=True)

    tsr_values = np.linspace(1,12,100)
    omega_values = tsr_values*wind_speed/rotor_radius
    rpm_values = omega_values*60/(2*np.pi)
    torque_values = turbine_power/np.maximum(omega_values,1e-9)
    fig2 = go.Figure()
    fig2.add_trace(go.Scatter(x=tsr_values,y=rpm_values,mode="lines",name="RPM",line=dict(color="#65e6ad",width=2.5)))
    fig2.add_trace(go.Scatter(x=tsr_values,y=torque_values,mode="lines",name="Torque (N·m)",line=dict(color="#f4bd62",width=2.5),yaxis="y2"))
    fig2.update_layout(xaxis_title="Tip-speed ratio",yaxis=dict(title="Rotor speed (RPM)"),yaxis2=dict(title="Torque (N·m)",overlaying="y",side="right",showgrid=False))
    st.plotly_chart(chart_layout(fig2,350),use_container_width=True)

    st.markdown("#### Parameter sweep data")
    sweep = pd.DataFrame({"Cp":cp_values,"Estimated power (W)":cp_power})
    st.dataframe(sweep.iloc[::5].round(3),use_container_width=True,hide_index=True)
    st.download_button("Download Cp sweep (CSV)",sweep.to_csv(index=False).encode("utf-8"),"wind_turbine_cp_sweep.csv","text/csv")

    summary = pd.DataFrame({
        "Parameter":["Wind speed","Air density","Rotor radius","Blade count","Swept area","Cp","TSR","Available wind power","Betz-limit power","Turbine output","Rotor speed","Shaft torque"],
        "Value":[f"{wind_speed:.2f} m/s",f"{air_density:.3f} kg/m³",f"{rotor_radius:.2f} m",str(blade_count),f"{swept_area:.2f} m²",f"{cp:.3f}",f"{tsr:.2f}",f"{wind_power:.2f} W",f"{betz_power:.2f} W",f"{turbine_power:.2f} W",f"{rpm:.2f} RPM",f"{torque:.2f} N·m"]
    })
    st.markdown("#### Current design report")
    st.dataframe(summary,use_container_width=True,hide_index=True)
    st.download_button("Download design report (CSV)",summary.to_csv(index=False).encode("utf-8"),"wind_turbine_design_report.csv","text/csv")

# ---------- Model notes ----------
else:
    st.markdown('<div class="eyebrow">04 / ENGINEERING REFERENCE</div>', unsafe_allow_html=True)
    st.markdown("### Model assumptions & equations")
    st.markdown("This application is an educational steady-state performance calculator. It is not connected to a physical turbine, weather station or SCADA system.")
    with st.expander("Wind power available",expanded=True):
        st.latex(r"P_{wind}=\frac{1}{2}\rho A V^3")
        st.write("ρ is air density, A is rotor swept area and V is wind speed.")
    with st.expander("Rotor swept area"):
        st.latex(r"A=\pi R^2")
        st.write("R is the rotor radius.")
    with st.expander("Betz limit"):
        st.latex(r"C_{p,max}=\frac{16}{27}\\approx 0.593")
        st.write("An ideal actuator-disk turbine cannot extract more than approximately 59.3% of the kinetic power in an unbounded wind stream.")
    with st.expander("Turbine power"):
        st.latex(r"P_t=C_p P_{wind}")
        st.write("Cp is the selected power coefficient and is constrained to the theoretical Betz limit.")
    with st.expander("Tip-speed ratio and rotor speed"):
        st.latex(r"\lambda=\frac{\omega R}{V},\\qquad RPM=\frac{\omega 60}{2\pi}")
        st.write("The tip-speed ratio relates blade-tip speed to incoming wind speed.")
    with st.expander("Shaft torque"):
        st.latex(r"T=\frac{P_t}{\omega}")
        st.write("Torque is calculated from shaft power divided by angular velocity.")
    st.warning("Limitations: constant Cp, uniform steady wind, constant air density, no blade-element momentum solver, no wake model, no turbulence, no generator / drivetrain efficiency and no structural-load calculation. Do not use these estimates for certified design or operational decisions.")

# ---------- Footer ----------
st.markdown("---")
st.markdown(
    '<div style="display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;color:#7890a4;font:10px DM Mono,monospace;letter-spacing:.08em">'
    '<span>WINDCORE · WIND TURBINE PERFORMANCE SIMULATOR</span>'
    '<span>EDUCATIONAL MODEL · BUILD 02</span></div>',
    unsafe_allow_html=True,
)
