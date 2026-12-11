import rasterio
from rasterio.windows import from_bounds
import numpy as np
import matplotlib.pyplot as plt

# 1. Load ESA Copernicus 30m DEM for Rome (N41, E012)
dem_path = "rome_dem.tif"
# Bounding box covering Colosseum, Palatine Hill, and Roman Forum
west, south, east, north = 12.4820, 41.8840, 12.5000, 41.8960

with rasterio.open(dem_path) as src:
    window = from_bounds(west, south, east, north, src.transform)
    elevation = src.read(1, window=window).astype(float)

# 2. Compute Terrain Slope (in degrees) using 30m pixel spacing
dx, dy = 30.0, 30.0
grad_y, grad_x = np.gradient(elevation, dy, dx)
slope_rad = np.arctan(np.sqrt(grad_x**2 + grad_y**2))
slope_deg = np.degrees(slope_rad)

# 3. Classify Archaeological Vulnerability Zones
# Low-lying basin (< 25m elevation) -> Water runoff / stagnation risk (Colosseum floor)
# Steep terrain (> 8 degrees slope) -> Structural erosion risk (Palatine Hill slopes)
low_basin_mask = elevation < 25.0
steep_slope_mask = slope_deg > 8.0

print("\n=== COLOSSEUM & PALATINE HILL TERRAIN ANALYSIS (PYTHON + COPERNICUS 30m DEM) ===")
print(f"Elevation Range: {elevation.min():.2f} m to {elevation.max():.2f} m (Mean: {elevation.mean():.2f} m)")
print(f"Slope Range:     {slope_deg.min():.2f}° to {slope_deg.max():.2f}° (Mean: {slope_deg.mean():.2f}°)")
print(f"Low-Lying Basin (<25m) Area Share:  {np.mean(low_basin_mask)*100:.1f}% (Water Stagnation Risk)")
print(f"Steep Slope (>8°) Area Share:       {np.mean(steep_slope_mask)*100:.1f}% (Erosion Vulnerability)")

# 4. Generate Publication-Ready 3-Panel Scientific Figure
fig, axes = plt.subplots(1, 3, figsize=(16, 5.2), dpi=300)
fig.patch.set_facecolor("#0f172a")

titles = [
    "1. Digital Elevation Model (m)",
    "2. Terrain Slope Gradient (Degrees)",
    "3. Heritage Vulnerability Zones"
]

# Panel 1: Elevation
im0 = axes[0].imshow(elevation, cmap="terrain", extent=[west, east, south, north])
cbar0 = plt.colorbar(im0, ax=axes[0], fraction=0.046, pad=0.04)
cbar0.set_label("Elevation (m)", color="white")
cbar0.ax.yaxis.set_tick_params(color="white")
plt.setp(cbar0.ax.get_yticklabels(), color="white")

# Panel 2: Slope
im1 = axes[1].imshow(slope_deg, cmap="inferno", extent=[west, east, south, north])
cbar1 = plt.colorbar(im1, ax=axes[1], fraction=0.046, pad=0.04)
cbar1.set_label("Slope (°)", color="white")
cbar1.ax.yaxis.set_tick_params(color="white")
plt.setp(cbar1.ax.get_yticklabels(), color="white")

# Panel 3: Vulnerability Classification (0 = Stable, 1 = Basin Runoff Risk, 2 = Steep Erosion Risk)
vuln_map = np.zeros_like(elevation)
vuln_map[low_basin_mask] = 1
vuln_map[steep_slope_mask] = 2

from matplotlib.colors import ListedColormap
cmap_vuln = ListedColormap(["#1e293b", "#38bdf8", "#f43f5e"])
im2 = axes[2].imshow(vuln_map, cmap=cmap_vuln, vmin=0, vmax=2, extent=[west, east, south, north])
cbar2 = plt.colorbar(im2, ax=axes[2], ticks=[0.33, 1.0, 1.67], fraction=0.046, pad=0.04)
cbar2.ax.set_yticklabels(["Stable", "Basin Runoff\n(<25m)", "Steep Slope\n(>8°)"], color="white", fontsize=8)

# Mark Colosseum & Palatine Hill coordinates
for ax, title in zip(axes, titles):
    ax.scatter(12.4922, 41.8902, color="cyan", edgecolor="black", s=60, zorder=5, label="Colosseum")
    ax.scatter(12.4875, 41.8893, color="yellow", edgecolor="black", s=60, zorder=5, label="Palatine Hill")
    ax.set_title(title, color="white", fontsize=11, fontweight="bold", pad=10)
    ax.set_xlabel("Longitude (°E)", color="#cbd5e1", fontsize=9)
    ax.set_ylabel("Latitude (°N)", color="#cbd5e1", fontsize=9)
    ax.tick_params(colors="#94a3b8", labelsize=8)
    ax.legend(loc="upper right", fontsize=8, facecolor="#1e293b", labelcolor="white")

plt.suptitle(
    "Automated GeoAI Terrain & Heritage Vulnerability Analysis: Colosseum & Palatine Hill (Rome, Italy)",
    color="white", fontsize=13, fontweight="bold", y=1.02
)
plt.tight_layout()
output_file = "colosseum_python_terrain_analysis.png"
plt.savefig(output_file, dpi=300, bbox_inches="tight", facecolor=fig.get_facecolor())
print(f"\nSaved visualization to: {output_file}")
