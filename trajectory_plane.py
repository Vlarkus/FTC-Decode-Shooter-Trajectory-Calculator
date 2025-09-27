import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

def show(dataset):
    st.subheader("Trajectory Plane (distance vs height)")

    shooter = dataset["shooter"]
    target = dataset["target"]

    # Distance in XY plane
    dist = np.sqrt((target.x - shooter.x)**2 + (target.y - shooter.y)**2)

    # Points for plotting
    xs = [0, dist]
    ys = [shooter.z, target.z]

    fig, ax = plt.subplots(figsize=(6, 4))
    ax.scatter(0, shooter.z, c="green", s=100, label="Shooter")
    ax.scatter(dist, target.z, c="red", s=100, label="Target")
    ax.plot(xs, ys, "--", color="gray")  # just to connect them visually

    ax.set_xlabel("Distance (Shooter → Target)")
    ax.set_ylabel("Height (Z)")
    ax.set_xlim(0, 6)
    ax.set_ylim(0, 6)
    ax.legend()
    st.pyplot(fig, use_container_width=True)
