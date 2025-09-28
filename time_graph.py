

import streamlit as st
import numpy as np
import plotly.graph_objects as go
from stats import trajectory_points, flight_time, g
import matplotlib.image as mpimg

# Load the field image once, with downsampling for speed
img = mpimg.imread("field.png")

# Downsample factor (bigger = faster, smaller = sharper)
factor = 5
img = img[::factor, ::factor]

nx, ny = img.shape[1], img.shape[0]
x_img = np.linspace(0, 3.66, nx)
y_img = np.linspace(0, 3.66, ny)
X_img, Y_img = np.meshgrid(x_img, y_img)
Z_img = np.zeros_like(X_img)


def show(dataset):
    st.subheader("Trajectory Time Graph")

    target = dataset["target"]
    v = dataset["velocity"]

    # Field grid resolution
    N = 20  # number of samples per axis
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

            # Time of flight low arc
            t_low = flight_time(d, v, theta_low)
            Z_low[i, j] = t_low if t_low is not None else np.nan

            # Time of flight high arc
            t_high = flight_time(d, v, theta_high)
            Z_high[i, j] = t_high if t_high is not None else np.nan

    # Build 3D surface plot
    fig = go.Figure()

    fig.add_trace(go.Surface(
        x=X, y=Y, z=Z_low,
        colorscale=[[0, "orange"], [1, "orange"]],
        opacity=0.7,
        name="Low arc time",
        showscale=False
    ))

    fig.add_trace(go.Surface(
        x=X, y=Y, z=Z_high,
        colorscale=[[0, "blue"], [1, "blue"]],
        opacity=0.7,
        name="High arc time",
        showscale=False

    ))

    fig.add_trace(
            go.Surface(
                x=X_img,
                y=Y_img,
                z=Z_img,
                surfacecolor=img[::-1, :, 0],  # flip vertically, use red channel
                colorscale="Gray",          # colorful rendering
                showscale=False,
                opacity=1.0,
                name="Field"
            )
        )
    
    fig.update_layout(
        width=1000,
        height=800,
        scene=dict(
            xaxis=dict(range=[0, 3.66], title="Shooter X"),
            yaxis=dict(range=[0, 3.66], title="Shooter Y"),
            zaxis=dict(range=[0, 3], title="Travel Time (s)"),  # or "Time (s)" for timegraph
            aspectmode="cube",
            camera=dict(
                eye=dict(x=2.5, y=-2.5, z=0.5)
            )
        )
    )


    st.plotly_chart(fig, use_container_width=True)
