import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

g = 9.8  # gravity

def launch_angles(v, d, z0, zt):
    term = v**4 - g * (g * d**2 + 2 * (zt - z0) * v**2)
    if term < 0:
        return []  # no real solution
    sqrt_term = np.sqrt(term)
    theta_high = np.arctan((v**2 + sqrt_term) / (g * d))
    theta_low = np.arctan((v**2 - sqrt_term) / (g * d))
    return [theta_low, theta_high]  # always return low first, high second

def trajectory(xs, v, theta, z0):
    return z0 + xs*np.tan(theta) - (g * xs**2) / (2 * v**2 * np.cos(theta)**2)

def min_velocity(d, z0, zt, g=9.8):
    dz = zt - z0
    inside = g * dz + np.sqrt((g * dz)**2 + (g * d)**2)
    if inside < 0:
        return None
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

    # create a 300x300 pixel figure (3in x 3in @ 100 DPI)
    fig, ax = plt.subplots(figsize=(3, 3), dpi=100)
    ax.axhline(y=0.48, color="red", linestyle="--", label="18in height limit")
    ax.axhline(y=2.44, color="black", linestyle="--", label="8ft height limit")
    
    if not thetas:
        ax.text(d/2, (z0+zt)/2, "No valid trajectory", color="black", ha="center")
    else:
        xs = np.linspace(0, d, 200)

        # Low arc
        zs_low = trajectory(xs, v, thetas[0], z0)
        ax.plot(xs, zs_low, color="orange", label=f"Low arc (θ={np.degrees(thetas[0]):.1f}°)")

        # High arc
        zs_high = trajectory(xs, v, thetas[1], z0)
        ax.plot(xs, zs_high, color="blue", label=f"High arc (θ={np.degrees(thetas[1]):.1f}°)")

    # 🔹 Always render min velocity trajectory (purple)
    if min_v is not None:
        theta_min = np.arctan(min_v**2 / (g * d))
        xs = np.linspace(0, d, 200)
        zs_min = trajectory(xs, min_v, theta_min, z0)
        ax.plot(xs, zs_min, color="purple", linestyle="--", linewidth=2,
                label=f"Min velocity arc ({min_v:.2f} m/s, θ={np.degrees(theta_min):.1f}°)")

    ax.scatter(0, z0, c="green", s=60, label="Shooter")
    ax.scatter(d, zt, c="red", s=60, label="Target")

    ax.set_xlabel("Distance (Shooter → Target)")
    ax.set_ylabel("Height (Z)")
    ax.set_xlim(0, 6)
    ax.set_ylim(0, 6)
    # place legend further below the plot
    ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.25), ncol=2)
    fig.subplots_adjust(bottom=0.32)
    st.pyplot(fig, use_container_width=False)

