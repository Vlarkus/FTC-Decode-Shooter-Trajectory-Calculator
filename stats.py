import streamlit as st
import numpy as np

def show(dataset):
    st.subheader("Statistics")
    shooter = dataset["shooter"]
    target = dataset["target"]

    distance = np.linalg.norm([
        target.x - shooter.x,
        target.y - shooter.y,
        target.z - shooter.z
    ])

    st.write("Shooter position:", (shooter.x, shooter.y, shooter.z))
    st.write("Target position:", (target.x, target.y, target.z))
    st.write("Distance (Euclidean):", distance)
