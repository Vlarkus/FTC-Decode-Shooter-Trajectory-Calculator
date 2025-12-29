# velocity_volume.py

import streamlit as st
import numpy as np
import plotly.graph_objects as go
from stats import trajectory_points, arc_length, g
from trajectory_plane import min_velocity  # Import the min_velocity function

def show_velocity_volume(dataset):
    st.subheader("Velocity Volume Representation")

    # Extract relevant data from the dataset
    target = dataset["target"]
    min_velocity_value = dataset["min_velocity"]
    
    # Compute maximum velocity at 57 degrees
    max_velocity = min_velocity(0, dataset["shooter"].z, target.z)  
 
    if max_velocity is None:
        st.error("Failed to compute maximum velocity.")
        return
    
    # Field grid resolution
    N = 20
    xs = np.linspace(0, 3.66, N)
    ys = np.linspace(0, 3.66, N)
    X, Y = np.meshgrid(xs, ys)

    Z_low = np.full_like(X, np.nan, dtype=float)
    Z_high = np.full_like(X, np.nan, dtype=float)

    velocity_steps = np.linspace(min_velocity_value, max_velocity, 10)

    for i in range(N):
        for j in range(N):
            x0, y0, z0 = X[i, j], Y[i, j], 0.0
            dx = target.x - x0
            dy = target.y - y0
            dz = target.z - z0
            d = np.sqrt(dx**2 + dy**2)

            if d == 0:
                continue  # Skip if at the target location

            for v in velocity_steps:
                term = v**4 - g * (g * d**2 + 2 * dz * v**2)
                if term < 0:
                    continue

                sqrt_term = np.sqrt(term)
                theta_low = np.arctan((v**2 - sqrt_term) / (g * d))
                theta_high = np.arctan((v**2 + sqrt_term) / (g * d))

                # Getting the heights for the volume representation
                xs_traj_low, zs_traj_low = trajectory_points(v, theta_low, d, z0)
                Z_low[i, j] = arc_length(xs_traj_low, zs_traj_low)

                xs_traj_high, zs_traj_high = trajectory_points(v, theta_high, d, z0)
                Z_high[i, j] = arc_length(xs_traj_high, zs_traj_high)

    # Build the 3D volume plot
    fig = go.Figure()

    # Add the lower surface (minimum velocity)
    fig.add_trace(go.Surface(
        x=X, y=Y, z=Z_low,
        colorscale=[[0, "red"], [1, "red"]],
        opacity=0.5,
        name="Minimum Velocity Surface",
        showscale=True
    ))

    # Add the upper surface (maximum velocity at 57 degrees)
    fig.add_trace(go.Surface(
        x=X, y=Y, z=Z_high,
        colorscale=[[0, "green"], [1, "green"]],
        opacity=0.5,
        name="Maximum Velocity Surface at 57°",
        showscale=True
    ))

    # Set layout for better visualization
    fig.update_layout(
        title="Velocity Volume Representation for Shooter Trajectory",
        width=1000,
        height=800,
        scene=dict(
            xaxis=dict(range=[0, 3.66], title="Shooter X"),
            yaxis=dict(range=[0, 3.66], title="Shooter Y"),
            zaxis=dict(title="Velocity Arc Length (m)"),
            aspectmode="cube"
        )
    )

    st.plotly_chart(fig, use_container_width=True)
