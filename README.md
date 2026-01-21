# NASA-Integrated 3D Orbital Visualizer 🚀

A high-fidelity Python simulator that reconstructs the Solar System using live ephemeris data from the **NASA JPL Horizons API**.

## 🛠️ Technical Overview
This project moves beyond circular approximations by implementing **Keplerian Dynamics**. It fetches real-time orbital elements to model planetary paths as accurate ellipses with precise 3D inclinations.

### Key Features
- **Live Data Pipeline:** Utilizes `Astroquery` to interface with NASA JPL databases.
- **Keplerian Geometry:** Implements focal shifts and eccentricity-based semi-minor axis calculations ($b = a \sqrt{1 - e^2}$).
- **3D Spatial Mapping:** Applies rotation matrices to account for orbital inclination relative to the Ecliptic plane.
- **Visual Telemetry:** A "calculated" console output simulating real-time data acquisition.

## 📦 Installation
Ensure you have Python 3.11+ installed. Install the required dependencies:

```bash
pip install numpy matplotlib astroquery