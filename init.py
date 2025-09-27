import streamlit as st
import data
import field_plane
import stats
import trajectory_plane
import view3d
import trajectory_plane

st.set_page_config(page_title="Shooter Trajectory App", layout="wide")
st.title("Shooter Trajectory Calculations")

# Load default data
dataset = data.default_points()

# Sidebar controls
st.sidebar.header("Shooter Controls")
sx = st.sidebar.slider("Shooter X", 0.00, 4.00, float(dataset["shooter"].x), step=0.1)
sy = st.sidebar.slider("Shooter Y", 0.00, 4.00, float(dataset["shooter"].y), step=0.1)
sz = st.sidebar.slider("Shooter Z", 0.00, 4.00, float(dataset["shooter"].z), step=0.1)

st.sidebar.header("Target Controls")
tx = st.sidebar.slider("Target X", 0.00, 4.00, float(dataset["target"].x), step=0.1)
ty = st.sidebar.slider("Target Y", 0.00, 4.00, float(dataset["target"].y), step=0.1)
tz = st.sidebar.slider("Target Z", 0.00, 4.00, float(dataset["target"].z), step=0.1)

# Update dataset
dataset["shooter"].x, dataset["shooter"].y, dataset["shooter"].z = sx, sy, sz
dataset["target"].x, dataset["target"].y, dataset["target"].z = tx, ty, tz

# Full width stacked layout
field_plane.show(dataset)
trajectory_plane.show(dataset)
view3d.show(dataset)
stats.show(dataset)
