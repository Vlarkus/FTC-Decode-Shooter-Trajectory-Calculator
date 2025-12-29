# Shooter Trajectory Calculator

An interactive physics-based calculator for visualizing projectile motion in the **FTC DECODE** season field.  
Built with **Python** and **Streamlit**, this tool lets you adjust shooter/target positions and visualize trajectory arcs in 2D and 3D.

---

## Features

- **Shooter & Target Controls**  
  - Adjust X, Y, and Z coordinates for shooter and target.  
  - Real-time updates across all plots.

- **Velocity Controls**  
  - Set current launch velocity.  
  - Automatically calculates minimum velocity needed.  

- **Visualizations**  
  - **2D Field View (X–Y projection):** top-down view of shooter and target placement.  
  - **Trajectory Plane (distance vs. height):** shows low arc, high arc, and minimum-velocity arc.  
  - **3D View:** full trajectory visualization in three dimensions.  
  - **Data Tables & Graphs:** velocity, path length, and flight time comparisons.  

---

## Requirements

- Python 3.8+
- [Streamlit](https://streamlit.io/)
- Standard scientific libraries (`numpy`, `matplotlib`, `plotly`, etc.)

---

## Setup

1. **Clone the repository**  
```bash
git clone https://github.com/Vlarkus/FTC-Decode-Shooter-Trajectory-Calculator
cd ./FTC-Decode-Shooter-Trajectory-Calculator
```

2. **Create and activate a virtual environment**  
   - macOS/Linux:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```
   - Windows (PowerShell):
   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

3. **Install dependencies**  
```bash
pip install -r requirements.txt
```
Curently missing requirements.txt =(

---

## Usage

Start the Streamlit app:

```bash
streamlit run init.py
```

Then open the link shown in your terminal (usually `http://localhost:8501`).

## License

MIT License. See [LICENSE](LICENSE) for details.
