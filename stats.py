import streamlit as st
import numpy as np
import pandas as pd

g = 9.8  # gravity

def trajectory_points(v, theta, d, z0, g=9.8, steps=200):
    """Generate (x, z) points for a trajectory."""
    xs = np.linspace(0, d, steps)
    zs = z0 + xs*np.tan(theta) - (g * xs**2) / (2 * v**2 * np.cos(theta)**2)
    return xs, zs

def arc_length(xs, zs):
    """Approximate arc length by summing segment distances."""
    dx = np.diff(xs)
    dz = np.diff(zs)
    return np.sum(np.sqrt(dx**2 + dz**2))

def flight_time(d, v, theta):
    """Time of flight = horizontal distance / horizontal velocity."""
    vx = v * np.cos(theta)
    if vx <= 0:
        return None
    return d / vx

def show(dataset):
    st.subheader("Statistics")

    shooter = dataset["shooter"]
    target = dataset["target"]
    v = dataset["velocity"]
    min_v = dataset["min_velocity"]

    # Positions
    st.write("Shooter position:", (shooter.x, shooter.y, shooter.z))
    st.write("Target position:", (target.x, target.y, target.z))
    st.write("")

    # Horizontal distance and height difference
    dx = target.x - shooter.x
    dy = target.y - shooter.y
    dz = target.z - shooter.z
    d = np.sqrt(dx**2 + dy**2)
    z0 = shooter.z

    rows = []

    # Discriminant
    term = v**4 - g * (g * d**2 + 2 * dz * v**2)
    if term >= 0:
        sqrt_term = np.sqrt(term)
        theta_low = np.arctan((v**2 - sqrt_term) / (g * d))
        theta_high = np.arctan((v**2 + sqrt_term) / (g * d))

        # Low arc
        xs, zs = trajectory_points(v, theta_low, d, z0)
        rows.append({
            "Arc": "Low arc",
            "Velocity (m/s)": f"{v:.2f}",
            "Path length (m)": f"{arc_length(xs, zs):.2f}",
            "Time (s)": f"{flight_time(d, v, theta_low):.2f}"
        })

        # High arc
        xs, zs = trajectory_points(v, theta_high, d, z0)
        rows.append({
            "Arc": "High arc",
            "Velocity (m/s)": f"{v:.2f}",
            "Path length (m)": f"{arc_length(xs, zs):.2f}",
            "Time (s)": f"{flight_time(d, v, theta_high):.2f}"
        })

    # Minimal velocity arc
    if min_v is not None:
        theta_min = np.arctan(min_v**2 / (g * d))
        xs, zs = trajectory_points(min_v, theta_min, d, z0)
        rows.append({
            "Arc": f"Minimal velocity arc ({min_v:.2f} m/s)",
            "Velocity (m/s)": f"{min_v:.2f}",
            "Path length (m)": f"{arc_length(xs, zs):.2f}",
            "Time (s)": f"{flight_time(d, min_v, theta_min):.2f}"
        })

    # Convert to table
    if rows:
        df = pd.DataFrame(rows)
        st.table(df)
    else:
        st.error("No valid trajectories for current velocity")
