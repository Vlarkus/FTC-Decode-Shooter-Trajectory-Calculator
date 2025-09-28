import streamlit as st
import plotly.graph_objects as go
import numpy as np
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

def render_trajectories(fig, dataset, g=9.8):
    shooter = dataset["shooter"]
    target = dataset["target"]
    v = dataset["velocity"]
    min_velocity = dataset["min_velocity"]

    # Shooter / Target positions
    x0, y0, z0 = shooter.x, shooter.y, shooter.z
    x1, y1, z1 = target.x, target.y, target.z

    # Horizontal distance and direction
    dx, dy = x1 - x0, y1 - y0
    d = np.sqrt(dx**2 + dy**2)
    if d == 0:
        return  # avoid divide by zero
    ux, uy = dx / d, dy / d  # unit vector in XY plane

    # Height difference
    dz = z1 - z0

    # Define trajectory function
    def trajectory(xs, theta, v_used):
        return z0 + xs * np.tan(theta) - (g * xs**2) / (
            2 * v_used**2 * np.cos(theta) ** 2
        )

    # --- Current velocity arcs ---
    term = v**4 - g * (g * d**2 + 2 * dz * v**2)
    if term >= 0:
        sqrt_term = np.sqrt(term)
        theta_low = np.arctan((v**2 - sqrt_term) / (g * d))
        theta_high = np.arctan((v**2 + sqrt_term) / (g * d))

        xs = np.linspace(0, d, 200)

        # Low arc (orange)
        zs_low = trajectory(xs, theta_low, v)
        X_low = x0 + xs * ux
        Y_low = y0 + xs * uy
        fig.add_trace(
            go.Scatter3d(
                x=X_low,
                y=Y_low,
                z=zs_low,
                mode="lines",
                line=dict(color="orange", width=5),
                name="Low arc",
            )
        )

        # High arc (blue)
        zs_high = trajectory(xs, theta_high, v)
        X_high = x0 + xs * ux
        Y_high = y0 + xs * uy
        fig.add_trace(
            go.Scatter3d(
                x=X_high,
                y=Y_high,
                z=zs_high,
                mode="lines",
                line=dict(color="blue", width=5),
                name="High arc",
            )
        )

        # Min velocity arc (purple)
        theta_min = np.arctan(min_velocity**2 / (g * d))
        zs_min = z0 + xs * np.tan(theta_min) - (g * xs**2) / (
            2 * min_velocity**2 * np.cos(theta_min) ** 2
        )
        X_min = x0 + xs * ux
        Y_min = y0 + xs * uy
        fig.add_trace(
            go.Scatter3d(
                x=X_min,
                y=Y_min,
                z=zs_min,
                mode="lines",
                line=dict(color="purple", width=4, dash="dot"),
                name=f"Min velocity arc ({min_velocity:.2f} m/s)",
            )
        )

def show(dataset):
    st.subheader("3D View")

    shooter = dataset["shooter"]
    target = dataset["target"]

    fig = go.Figure()

    # Goal polygon
    a, b, c, d = [2.7, 2.95, 2.92, 3.66]
    points = [
        (b, d, 1),
        (d, a, 1),
        (b, d, 0),
        (d, a, 0),
    ]
    x, y, z = zip(*points)
    i = [0, 1]
    j = [1, 2]
    k = [2, 3]

    fig.add_trace(
        go.Mesh3d(
            x=x,
            y=y,
            z=z,
            i=i,
            j=j,
            k=k,
            color="red",
            opacity=0.5,
            name="Polygon",
        )
    )

    # Field image on the floor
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

    field_length = 3.66
    fig.update_layout(
        width=1000,
        height=800,
        scene=dict(
            xaxis=dict(range=[0, field_length], title="X", dtick=1),
            yaxis=dict(range=[0, field_length], title="Y", dtick=1),
            zaxis=dict(range=[0, 6], title="Z", dtick=1),
            aspectmode="manual",
            aspectratio=dict(x=1, y=1, z=2),
            camera=dict(
                eye=dict(x=2.5, y=-2.5, z=0.5)
            )
        )
    )

    # Trajectories
    render_trajectories(fig, dataset)

    # Shooter
    fig.add_trace(
        go.Scatter3d(
            x=[shooter.x],
            y=[shooter.y],
            z=[shooter.z],
            mode="markers",
            marker=dict(size=6, color="green"),
            name="Shooter",
        )
    )

    # Target
    fig.add_trace(
        go.Scatter3d(
            x=[target.x],
            y=[target.y],
            z=[target.z],
            mode="markers",
            marker=dict(size=6, color="red"),
            name="Target",
        )
    )

    st.plotly_chart(fig, use_container_width=True)
