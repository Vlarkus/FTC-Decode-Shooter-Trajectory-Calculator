import streamlit as st
import numpy as np
import plotly.graph_objects as go
from stats import trajectory_points, arc_length, g
import matplotlib.image as mpimg
import matplotlib.colors as mcolors

# Load your image
img = mpimg.imread("field.png")

# Convert image to uint8 RGB
if img.max() <= 1.0:
    img_rgb = (img * 255).astype(np.uint8)
else:
    img_rgb = img.astype(np.uint8)

ny, nx, _ = img_rgb.shape

# Build X, Y grid for field size
x_img = np.linspace(0, 3.66, nx)
y_img = np.linspace(3.66, 0, ny)  # flip vertically
X_img, Y_img = np.meshgrid(x_img, y_img)
Z_img = np.zeros_like(X_img)

# Convert RGB → hex for colorscale

hex_colors = np.array([
    [mcolors.to_hex(pixel / 255.0) for pixel in row]  # normalize here
    for row in img_rgb
])

# Flatten unique colors for mapping
unique_colors = np.unique(hex_colors)
color_map = {
    c: i/(len(unique_colors)-1) if len(unique_colors) > 1 else 0
    for i, c in enumerate(unique_colors)
}
numeric_img = np.vectorize(color_map.get)(hex_colors)

def show(dataset):
    st.subheader("Trajectory Distance Graph")

    target = dataset["target"]
    v = dataset["velocity"]

    # Field grid resolution
    N = 20
    xs = np.linspace(0, 3.66, N)
    ys = np.linspace(0, 3.66, N)
    X, Y = np.meshgrid(xs, ys)

    Z_low = np.full_like(X, np.nan, dtype=float)
    Z_high = np.full_like(X, np.nan, dtype=float)

    for i in range(N):
        for j in range(N):
            x0, y0, z0 = X[i, j], Y[i, j], 0.0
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

            xs_traj, zs_traj = trajectory_points(v, theta_low, d, z0)
            Z_low[i, j] = arc_length(xs_traj, zs_traj)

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

    # Add colorful field image on the floor
    fig.add_trace(go.Surface(
        x=X_img,
        y=Y_img,
        z=Z_img,
        surfacecolor=numeric_img,
        colorscale=[[i/(len(unique_colors)-1), c] for i, c in enumerate(unique_colors)],
        showscale=False,
        opacity=1.0
    ))

    fig.update_layout(
        width=1000,
        height=800,
        scene=dict(
            xaxis=dict(range=[0, 3.66], title="Shooter X"),
            yaxis=dict(range=[0, 3.66], title="Shooter Y"),
            zaxis=dict(range=[0, 15], title="Arc length (m)"),
            aspectmode="cube",
            camera=dict(
                eye=dict(x=2.5, y=-2.5, z=0.5)
            )
        )
    )

    st.plotly_chart(fig, use_container_width=True)
