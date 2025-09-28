
import streamlit as st
import numpy as np
import plotly.graph_objects as go
import matplotlib.image as mpimg

# Gravity constant
g = 9.8

# Load the field image once
img = mpimg.imread("field.png")

# Downsample factor for faster rendering
factor = 5
img = img[::factor, ::factor]

ny, nx = img.shape[0], img.shape[1]

# Build X, Y grid for field size
x_img = np.linspace(0, 3.66, nx)
y_img = np.linspace(3.66, 0, ny)  # flip vertically
X_img, Y_img = np.meshgrid(x_img, y_img)
Z_img = np.zeros_like(X_img)

def min_velocity(d, z0, zt, g=9.8):
    """Analytic minimum velocity to hit (d, zt) from (0, z0)."""
    dz = zt - z0
    inside = g * dz + np.sqrt((g * dz) ** 2 + (g * d) ** 2)
    if inside < 0:
        return None
    return np.sqrt(inside)

def show(dataset):
    st.subheader("Minimum Velocity Graph")

    target = dataset["target"]

    # Field grid resolution
    N = 20
    xs = np.linspace(0, 3.66, N)
    ys = np.linspace(0, 3.66, N)
    X, Y = np.meshgrid(xs, ys)

    Z_min = np.full_like(X, np.nan, dtype=float)

    for i in range(N):
        for j in range(N):
            x0, y0, z0 = X[i, j], Y[i, j], 0.0  # shooter at ground level
            dx = target.x - x0
            dy = target.y - y0
            dz = target.z - z0
            d = np.sqrt(dx**2 + dy**2)

            if d == 0:
                continue

            v_min = min_velocity(d, z0, target.z, g)
            Z_min[i, j] = v_min if v_min is not None else np.nan

    # Build 3D surface plot
    fig = go.Figure()

    # Minimum velocity surface (purple)
    fig.add_trace(go.Surface(
        x=X, y=Y, z=Z_min,
        colorscale=[[0, "purple"], [1, "purple"]],
        opacity=0.7,
        name="Minimum velocity",
        showscale=False
    ))

    # Add field image on the floor (grayscale for speed)
    gray_img = np.mean(img[:, :, :3], axis=2)
    fig.add_trace(go.Surface(
        x=X_img,
        y=Y_img,
        z=Z_img,
        surfacecolor=gray_img,
        colorscale="Gray",
        showscale=False,
        opacity=1.0,
        name="Field"
    ))

    fig.update_layout(
        width=1000,
        height=800,
        scene=dict(
            xaxis=dict(range=[0, 3.66], title="Shooter X"),
            yaxis=dict(range=[0, 3.66], title="Shooter Y"),
            zaxis=dict(range=[0, 15], title="Min Velocity (m/s)"),
            aspectmode="cube",
            camera=dict(
                eye=dict(x=2.5, y=-2.5, z=0.5)
            )
        )
    )

    st.plotly_chart(fig, use_container_width=True)
