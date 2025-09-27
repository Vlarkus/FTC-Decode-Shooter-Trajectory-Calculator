import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.image as mpimg

def show(dataset):
    st.subheader("2D Field View (X-Y projection)")

    shooter = dataset["shooter"]
    target = dataset["target"]

    fig, ax = plt.subplots(figsize=(6, 6))  # square aspect
    
    img = mpimg.imread("field.png")
    ax.imshow(img, extent=(0.00, 3.66, 0.00, 3.66), aspect="equal", alpha=0.6)

    ax.scatter(shooter.x, shooter.y, c="green", s=100, label="Shooter")
    ax.scatter(target.x, target.y, c="red", s=100, label="Target")

    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    ax.set_xlim(0, 4.5)
    ax.set_ylim(0, 4.5)
    ax.legend()
    st.pyplot(fig, use_container_width=True)  # <── ensures it fills the container
