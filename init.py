import streamlit as st
import numpy as np
import data
import distance_graph
import field_plane
import min_velocity_graph
import stats
import time_graph
import trajectory_plane
import view3d
from velocity_volume import show_velocity_volume  # Import the new function

st.set_page_config(page_title="Shooter Trajectory App", layout="wide")
st.title("Shooter Trajectory Calculations")

# Load default data
dataset = data.default_points()

st.sidebar.header("Shooter Controls")
sx = st.sidebar.number_input("Shooter X", min_value=0.0, max_value=4.0, value=float(dataset["shooter"].x), step=0.1)
sy = st.sidebar.number_input("Shooter Y", min_value=0.0, max_value=4.0, value=float(dataset["shooter"].y), step=0.1)
sz = st.sidebar.number_input("Shooter Z", min_value=0.0, max_value=4.0, value=float(dataset["shooter"].z), step=0.1)

st.sidebar.header("Target Controls")
tx = st.sidebar.number_input("Target X", min_value=0.0, max_value=4.0, value=float(dataset["target"].x), step=0.1)
ty = st.sidebar.number_input("Target Y", min_value=0.0, max_value=4.0, value=float(dataset["target"].y), step=0.1)
tz = st.sidebar.number_input("Target Z", min_value=0.0, max_value=4.0, value=float(dataset["target"].z), step=0.1)

# Update dataset positions
dataset["shooter"].x, dataset["shooter"].y, dataset["shooter"].z = sx, sy, sz
dataset["target"].x, dataset["target"].y, dataset["target"].z = tx, ty, tz

# ─── Velocity Controls ───
st.sidebar.header("Velocity Controls")

# Calculate min_v based on current Shooter/Target
d = np.sqrt((dataset["target"].x - dataset["shooter"].x)**2 +
            (dataset["target"].y - dataset["shooter"].y)**2)
z0, zt = dataset["shooter"].z, dataset["target"].z
min_v = trajectory_plane.min_velocity(d, z0, zt)

dataset["min_velocity"] = min_v   # 🔹 keep dataset in sync

if min_v is None:
    st.sidebar.text("No valid trajectory at any velocity")
    dataset["velocity"] = dataset["velocity"]  # keep old
else:
    st.sidebar.text(f"Minimum Velocity: {min_v:.2f} m/s")

    # Clamp to make sure current velocity ≥ min_v
    default_v = max(min_v, dataset["velocity"])

    v = st.sidebar.number_input(
        "Current Velocity",
        float(min_v),
        50.0,
        float(default_v),
        step=0.1
    )
    dataset["velocity"] = v

# ─── Main plots ───
field_plane.show(dataset)
trajectory_plane.show(dataset)
view3d.show(dataset)
stats.show(dataset)
# distance_graph.show(dataset)
# time_graph.show(dataset)
# min_velocity_graph.show(dataset)
show_velocity_volume(dataset) 
