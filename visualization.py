"""Generate visualizations for earthquake data and seismic risk."""

import pandas as pd
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt


def create_visualizations(data, risk_results):
    """Create and save four earthquake analysis graphs."""

    # Graph 1: Earthquake magnitude distribution
    plt.figure(figsize=(10, 6))
    plt.hist(data["mag"], bins=20, color="steelblue",
             edgecolor="black")
    plt.title("Earthquake Magnitude Distribution")
    plt.xlabel("Magnitude")
    plt.ylabel("Frequency")
    plt.tight_layout()
    plt.savefig("magnitude_distribution.png")
    plt.close()

    # Graph 2: Top 10 regions by earthquake frequency
    top_regions = risk_results.nlargest(10, "Frequency")

    plt.figure(figsize=(12, 6))
    plt.bar(top_regions["Region"],
            top_regions["Frequency"], color="orange")
    plt.title("Top 10 Regions by Earthquake Frequency")
    plt.xlabel("Region")
    plt.ylabel("Number of Earthquakes")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig("regional_frequency.png")
    plt.close()

    # Graph 3: Geographical earthquake distribution
    plt.figure(figsize=(12, 6))
    plt.scatter(data["longitude"], data["latitude"],
                c=data["mag"], cmap="plasma",
                s=8, alpha=0.6)
    plt.colorbar(label="Magnitude")
    plt.title("Geographical Distribution of Earthquakes")
    plt.xlabel("Longitude")
    plt.ylabel("Latitude")
    plt.xlim(-180, 180)
    plt.ylim(-90, 90)
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig("earthquake_locations.png")
    plt.close()

    # Graph 4: Regional risk classification
    risk_counts = risk_results["Risk Level"].value_counts()

    colors = {"High": "red",
              "Medium": "orange",
              "Low": "green"}

    plt.figure(figsize=(8, 8))
    plt.pie(risk_counts,
            labels=risk_counts.index,
            autopct="%1.1f%%",
            colors=[colors[level] for level in risk_counts.index])
    plt.title("Regional Seismic Risk Classification")
    plt.tight_layout()
    plt.savefig("risk_distribution.png")
    plt.close()

    print("All four visualizations created successfully.")