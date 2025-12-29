# velocity_volume.py

import streamlit as st
import numpy as np
import plotly.graph_objects as go
from stats import trajectory_points, arc_length, g
from trajectory_plane import min_velocity
import matplotlib.image as mpimg

def show_velocity_volume(dataset):
    st.subheader("Velocity Volume Representation")

    # Load and process the field image
    img = mpimg.imread("field.png")  # Ensure this path is correct

    # Convert the image to uint8 RGB format
    if img.max() <= 1.0:
        img_rgb = (img * 255).astype(np.uint8)
    else:
        img_rgb = img.astype(np.uint8)

    ny, nx, _ = img_rgb.shape
    x_img = np.linspace(0, 3.66, nx)
    y_img = np.linspace(3.66, 0, ny)  # Flip vertically
    X_img, Y_img = np.meshgrid(x_img, y_img)
    Z_img = np.zeros_like(X_img)
    gray_img = np.mean(img[:, :, :3], axis=2) / 255.0

    # Extract relevant data from the dataset
    target = dataset["target"]
    min_velocity_value = dataset["min_velocity"]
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
                continue

            for v in velocity_steps:
                term = v**4 - g * (g * d**2 + 2 * dz * v**2)
                if term < 0:
                    continue

                sqrt_term = np.sqrt(term)
                theta_low = np.arctan((v**2 - sqrt_term) / (g * d))
                theta_high = np.arctan((v**2 + sqrt_term) / (g * d))

                xs_traj_low, zs_traj_low = trajectory_points(v, theta_low, d, z0)
                Z_low[i, j] = arc_length(xs_traj_low, zs_traj_low)

                xs_traj_high, zs_traj_high = trajectory_points(v, theta_high, d, z0)
                Z_high[i, j] = arc_length(xs_traj_high, zs_traj_high)

    # Build the 3D volume plot
    fig = go.Figure()

    # Add lower and upper surfaces
    fig.add_trace(go.Surface(
        x=X, y=Y, z=Z_low,
        colorscale=[[0, "red"], [1, "red"]],
        opacity=0.5,
        name="Minimum Velocity Surface",
        showscale=True
    ))

    fig.add_trace(go.Surface(
        x=X, y=Y, z=Z_high,
        colorscale=[[0, "green"], [1, "green"]],
        opacity=0.5,
        name="Maximum Velocity Surface at 57°",
        showscale=True
    ))

    # Add the image on the ground
    fig.add_trace(go.Surface(
        x=X_img,
        y=Y_img,
        z=Z_img,
        surfacecolor=gray_img,
        colorscale="Gray",
        showscale=False,
        opacity=1.0
    ))

    # Add markers for shooter and target
    fig.add_trace(go.Scatter3d(
        x=[dataset["shooter"].x],
        y=[dataset["shooter"].y],
        z=[dataset["shooter"].z],
        mode='markers',
        marker=dict(size=10, color='blue'),
        name="Shooter"
    ))

    fig.add_trace(go.Scatter3d(
        x=[dataset["target"].x],
        y=[dataset["target"].y],
        z=[dataset["target"].z]))
