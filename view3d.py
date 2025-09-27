import streamlit as st
import plotly.graph_objects as go

def show(dataset):
    st.subheader("3D View")

    shooter = dataset["shooter"]
    target = dataset["target"]

    fig = go.Figure()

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

    # Lock ranges and set tick spacing = 1
    fig.update_layout(
        scene=dict(
            xaxis=dict(range=[0, 4], title="X", dtick=1),
            yaxis=dict(range=[0, 4], title="Y", dtick=1),
            zaxis=dict(range=[0, 4], title="Z", dtick=1),
            aspectmode="cube"  # keep aspect ratio equal
        )
    )

    st.plotly_chart(fig, use_container_width=True)
