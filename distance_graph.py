import streamlit as st
import numpy as np
import plotly.graph_objects as go
from stats import trajectory_points, arc_length, g

def show(dataset):
    st.subheader("Trajectory Distance Graph")

    target = dataset["target"]
    v = dataset["velocity"]

    # Field grid resolution
    N = 20  # number of samples in each dimension
    xs = np.linspace(0, 3.66, N)
    ys = np.linspace(0, 3.66, N)
    X, Y = np.meshgrid(xs, ys)

    Z_low = np.full_like(X, np.nan, dtype=float)
    Z_high = np.full_like(X, np.nan, dtype=float)

    for i in range(N):
        for j in range(N):
            x0, y0, z0 = X[i, j], Y[i, j], 0.0  # shooter at ground level
            dx = target.x - x0
            dy = target.y - y0
            dz = target.z - z0
            d = np.sqrt(dx**2 + dy**2)

            if d == 0:
                continue

            term = v**4 - g * (g * d**2 + 2 * dz * v**2)
            if term < 0:
                continue

            sqrt_term = np.sqrt(term)
            theta_low = np.arctan((v**2 - sqrt_term) / (g * d))
            theta_high = np.arctan((v**2 + sqrt_term) / (g * d))

            # Low arc distance
            xs_traj, zs_traj = trajectory_points(v, theta_low, d, z0)
            Z_low[i, j] = arc_length(xs_traj, zs_traj)

            # High arc distance
            xs_traj, zs_traj = trajectory_points(v, theta_high, d, z0)
            Z_high[i, j] = arc_length(xs_traj, zs_traj)

    # Build 3D surface plot
    fig = go.Figure()

    fig.add_trace(go.Surface(
        x=X, y=Y, z=Z_low,
        colorscale=[[0, "orange"], [1, "orange"]],
        opacity=0.7,
        name="Low arc",
        showscale=False
    ))

    fig.add_trace(go.Surface(
        x=X, y=Y, z=Z_high,
        colorscale=[[0, "blue"], [1, "blue"]],
        opacity=0.7,
        name="High arc",
        showscale=False

    ))

    
    fig.update_layout(
        width=1000,    # pixel width of whole figure
        height=800,    # pixel height of whole figure
        scene=dict(
            xaxis=dict(range=[0, 3.66], title="Shooter X"),
            yaxis=dict(range=[0, 3.66], title="Shooter Y"),
            zaxis=dict(range=[0, 15], title="Arc length (m)"),
            aspectmode="cube"
        )
    )


    st.plotly_chart(fig, use_container_width=True)

