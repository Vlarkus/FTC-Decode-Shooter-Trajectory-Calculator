import streamlit as st
import plotly.graph_objects as go

import numpy as np
import plotly.graph_objects as go

def render_trajectories(fig, shooter, target, v, g=9.8):
    # Shooter / Target positions
    x0, y0, z0 = shooter.x, shooter.y, shooter.z
    x1, y1, z1 = target.x, target.y, target.z

    # Horizontal distance and direction
    dx, dy = x1 - x0, y1 - y0
    d = np.sqrt(dx**2 + dy**2)
    if d == 0:
        return  # avoid divide by zero
    ux, uy = dx/d, dy/d  # unit vector in XY plane

    # Solve launch angles (like in 2D code)
    dz = z1 - z0
    term = v**4 - g*(g*d**2 + 2*dz*v**2)
    if term < 0:
        return
    sqrt_term = np.sqrt(term)
    theta_low = np.arctan((v**2 - sqrt_term) / (g*d))
    theta_high = np.arctan((v**2 + sqrt_term) / (g*d))

    def trajectory(xs, theta):
        return z0 + xs*np.tan(theta) - (g * xs**2) / (2*v**2*np.cos(theta)**2)

    xs = np.linspace(0, d, 200)

    # Low arc
    zs_low = trajectory(xs, theta_low)
    X_low = x0 + xs*ux
    Y_low = y0 + xs*uy
    fig.add_trace(go.Scatter3d(
        x=X_low, y=Y_low, z=zs_low,
        mode="lines", line=dict(color="orange", width=5),
        name="Low arc"
    ))

    # High arc
    zs_high = trajectory(xs, theta_high)
    X_high = x0 + xs*ux
    Y_high = y0 + xs*uy
    fig.add_trace(go.Scatter3d(
        x=X_high, y=Y_high, z=zs_high,
        mode="lines", line=dict(color="blue", width=5),
        name="High arc"
    ))


def show(dataset):
    st.subheader("3D View")

    shooter = dataset["shooter"]
    target = dataset["target"]

    fig = go.Figure()


    # Goal

    points = [
        (2.92, 3.66, 1),
        (3.66, 2.92, 1),
        (2.92, 3.66, 0),
        (3.66, 2.92, 0),
    ]

    x, y, z = zip(*points)


    i = [0, 1]
    j = [1, 2]
    k = [2, 3]

    fig.add_trace(
        go.Mesh3d(
            x=x, y=y, z=z,
            i=i, j=j, k=k,
            color="red",
            opacity=0.5,
            name="Polygon"
        )
    )

    field_length = 3.66;
    fig.update_layout(
        scene=dict(
            xaxis=dict(range=[0, field_length], title="X", dtick=1),
            yaxis=dict(range=[0, field_length], title="Y", dtick=1),
            zaxis=dict(range=[0, 6], title="Z", dtick=1),
            aspectmode="manual",
            aspectratio=dict(x=1, y=1, z=2)
        )
    )

    # Trajectories
    render_trajectories(fig, shooter, target, dataset["velocity"])

    # Shooter
    fig.add_trace(go.Scatter3d(
        x=[shooter.x], y=[shooter.y], z=[shooter.z],
        mode="markers", marker=dict(size=6, color="green"), name="Shooter"
    ))

    # Target
    fig.add_trace(go.Scatter3d(
        x=[target.x], y=[target.y], z=[target.z],
        mode="markers", marker=dict(size=6, color="red"), name="Target"
    ))


    st.plotly_chart(fig, use_container_width=True)
