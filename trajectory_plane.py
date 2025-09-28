import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

g = 9.8  # gravity

def launch_angles(v, d, z0, zt):
    term = v**4 - g * (g * d**2 + 2 * (zt - z0) * v**2)
    if term < 0:
        return []  # no real solution
    sqrt_term = np.sqrt(term)
    theta1 = np.arctan((v**2 + sqrt_term) / (g * d))
    theta2 = np.arctan((v**2 - sqrt_term) / (g * d))
    return [theta1, theta2]

def trajectory(xs, v, theta, z0):
    return z0 + xs*np.tan(theta) - (g * xs**2) / (2 * v**2 * np.cos(theta)**2)

def min_velocity(d, z0, zt, g=9.8):
    """
    Analytic minimum velocity to hit (d, zt) from (0, z0) under gravity g.
    """
    dz = zt - z0
    inside = g * dz + np.sqrt((g * dz)**2 + (g * d)**2)
    if inside < 0:
        return None  # no solution
    return np.sqrt(inside)

def show(dataset):
    st.subheader("Trajectory Plane (distance vs height)")

    shooter = dataset["shooter"]
    target = dataset["target"]
    v = dataset["velocity"]

    d = np.sqrt((target.x - shooter.x)**2 + (target.y - shooter.y)**2)
    z0, zt = shooter.z, target.z

    # 🔹 Calculate and display min velocity every run
    min_v = min_velocity(d, z0, zt)
    if min_v is None:
        st.text("No valid velocity to reach target")
    else:
        st.text(f"Minimum Velocity: {min_v:.2f} m/s")

    # Trajectory plotting
    thetas = launch_angles(v, d, z0, zt)

    fig, ax = plt.subplots(figsize=(6, 6))
    ax.axhline(y=0.48, color="red", linestyle="--", label="18in height limit")
    ax.axhline(y=2.44, color="black", linestyle="--", label="8ft height limit")
    
    if not thetas:
        ax.text(d/2, (z0+zt)/2, "No valid trajectory", color="black", ha="center")
    else:
        xs = np.linspace(0, d, 200)
        for i, theta in enumerate(thetas):
            zs = trajectory(xs, v, theta, z0)
            ax.plot(xs, zs, label=f"Arc {i+1}: θ={np.degrees(theta):.1f}°")

    # 🔹 Always render min velocity trajectory (purple)
    if min_v is not None:
        theta_min = np.arctan(min_v**2 / (g * d))
        xs = np.linspace(0, d, 200)
        zs_min = trajectory(xs, min_v, theta_min, z0)
        ax.plot(xs, zs_min, color="purple", linestyle="--", linewidth=2,
                label=f"Arc @ v_min={min_v:.2f} m/s")

    ax.scatter(0, z0, c="green", s=100, label="Shooter")
    ax.scatter(d, zt, c="red", s=100, label="Target")

    ax.set_xlabel("Distance (Shooter → Target)")
    ax.set_ylabel("Height (Z)")
    ax.set_xlim(-1, 10)
    ax.set_ylim(-1, 10)
    ax.legend()
    st.pyplot(fig, use_container_width=True)
