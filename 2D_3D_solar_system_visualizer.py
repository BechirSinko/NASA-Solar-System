import numpy as np
import math
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from astroquery.jplhorizons import Horizons
import time
import sys

# Define the Planet IDs for NASA Horizons
planet_ids = {'Mercury': 199, 'Venus': 299, 'Earth': 399, 'Mars': 499, 
              'Jupiter': 599, 'Saturn': 699, 'Uranus': 799, 'Neptune': 899}

plt.style.use('dark_background')

# --- DATA ACQUISITION PHASE (The "Calculated" look for the video) ---
print("="*70)
print("INITIALIZING NASA JPL HORIZONS DATA STREAM...")
print("="*70)
time.sleep(1)

# We store the fetched data in lists so we can reuse it for both 2D and 3D plots
names = []
a_values = []
e_values = []
i_values = []

for name, target_id in planet_ids.items():
    sys.stdout.write(f"FETCHING EPHEMERIS FOR {name.upper()}...")
    sys.stdout.flush()
    
    # Query NASA for the real orbital elements
    try:
        obj = Horizons(id=target_id, location='@sun', epochs=None).elements()
        a = float(obj['a']) 
        e = float(obj['e'])
        incl = float(obj['incl'])
        
        names.append(name)
        a_values.append(a)
        e_values.append(e)
        i_values.append(incl)
        
        time.sleep(0.4) # Artificial delay for the video "calculation" effect
        sys.stdout.write(f" [SUCCESS] a={a:.2f} AU, e={e:.4f}\n")
    except Exception as err:
        sys.stdout.write(f" [ERROR] Could not reach NASA servers.\n")

print("="*70)
print("SYNCHRONIZATION COMPLETE. RENDERING VISUALIZATIONS...")
print("="*70)

# --- 2D VISUALIZATION ---
fig, ax = plt.subplots(figsize=(8, 8))
ax.scatter(0, 0, color='yellow', s=100, label='Sun')

for i in range(len(names)):
    a = a_values[i]
    e = e_values[i]
    
    b = a * np.sqrt(1 - e**2)
    focal_shift = a * e
    
    orbit_theta = np.linspace(0, 2*np.pi, 200)
    x = a * np.cos(orbit_theta) - focal_shift
    y = b * np.sin(orbit_theta)
    
    ax.plot(x, y, label=names[i], alpha=0.7)

ax.set_aspect('equal', 'box')
ax.set_xlabel('Distance (AU)')
ax.set_ylabel('Distance (AU)')
ax.set_title('2D Solar System - Live NASA Orbital Data')
ax.legend(loc='upper right', fontsize='x-small')
plt.grid(True, alpha=0.1)
plt.show()

# --- 3D VISUALIZATION ---
fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection='3d')
ax.scatter(0, 0, 0, color='yellow', s=150, label='Sun', edgecolors='orange')

for i in range(len(names)):
    a = a_values[i]
    e = e_values[i]
    incl = i_values[i]
    
    b = a * np.sqrt(1 - e**2)
    focal_shift = a * e
    
    theta = np.linspace(0, 2*np.pi, 250)
    x_orbit = a * np.cos(theta) - focal_shift
    y_orbit = b * np.sin(theta)
    
    incl_rad = np.radians(incl)
    x_final = x_orbit
    y_final = y_orbit * np.cos(incl_rad)
    z_final = y_orbit * np.sin(incl_rad)
    
    ax.plot(x_final, y_final, z_final, label=names[i])

ax.set_xlabel('X (AU)')
ax.set_ylabel('Y (AU)')
ax.set_zlabel('Z (AU)')
ax.set_title('3D Solar System - Precise Inclination & Eccentricity')
ax.legend(loc='upper left', bbox_to_anchor=(1, 1), fontsize='small')

# Set view distance to see inner planets clearly (change to 35 to see Neptune)
ax.set_xlim(-5, 5)
ax.set_ylim(-5, 5)
ax.set_zlim(-5, 5)

plt.show()