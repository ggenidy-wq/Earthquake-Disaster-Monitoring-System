"""
Earthquake and Disaster Monitoring System
Seismic Analyzer Module

This module creates earthquake objects and organizes
earthquake records by geographical region.
"""

import pandas as pd
import statistics
from earthquake import Earthquake
from visualization import create_visualizations

class SeismicAnalyzer:
    """Manage and analyze a collection of earthquakes."""

    def __init__(self, data):
        """Initialize the earthquake collection."""

        self.earthquakes = []
        self.regions = {}

        # Convert each record into an Earthquake object
        for index, row in data.iterrows():

            try:
                earthquake = Earthquake(
                    row["mag"],
                    row["place"],
                    row["depth"],
                    row["time"],
                    row["latitude"],
                    row["longitude"]
                )

                self.earthquakes.append(earthquake)

            except ValueError as error:
                print("Invalid earthquake record:", error)

            except TypeError as error:
                print("Invalid data type:", error)

    def group_by_region(self):
        """Group earthquake objects by geographical region."""

        self.regions = {}

        # Organize earthquakes using a dictionary
        for earthquake in self.earthquakes:

            region = earthquake.region

            if region not in self.regions:
                self.regions[region] = []

            self.regions[region].append(earthquake)

        return self.regions

    def display_summary(self):
        """Display a summary of the earthquake collection."""

        self.group_by_region()

        print("Earthquake Analysis Summary")
        print("Total earthquakes:", len(self.earthquakes))
        print("Total regions:", len(self.regions))

        # Find the earthquake with the highest magnitude
        if self.earthquakes:
            strongest = max(self.earthquakes)

            print("\nStrongest earthquake:")
            print(strongest)

    def calculate_statistics(self):
        """Calculate earthquake statistics for each region."""

        self.group_by_region()
        results = []

        # Calculate statistics for each geographical region
        for region, earthquakes in self.regions.items():

            magnitudes = []

            for earthquake in earthquakes:
                magnitudes.append(earthquake.magnitude)

            # Calculate frequency and magnitude statistics
            frequency = len(magnitudes)
            average = statistics.mean(magnitudes)
            median = statistics.median(magnitudes)
            highest = max(magnitudes)
            lowest = min(magnitudes)

            # Handle regions containing only one earthquake
            if frequency > 1:
                std_dev = statistics.stdev(magnitudes)
            else:
                std_dev = 0

            # Store regional statistics in a dictionary
            results.append({
                "Region": region,
                "Frequency": frequency,
                "Average Magnitude": round(average, 2),
                "Median Magnitude": round(median, 2),
                "Highest Magnitude": highest,
                "Lowest Magnitude": lowest,
                "Standard Deviation": round(std_dev, 2)
            })

        # Convert the results into a Pandas DataFrame
        return pd.DataFrame(results)
    def classify_risk(self):
        """Classify regions based on earthquake frequency and magnitude."""

        results = self.calculate_statistics()
        risk_levels = []

        # Determine the risk level for each region
        for index, row in results.iterrows():

            frequency = row["Frequency"]
            magnitude = row["Highest Magnitude"]

            if frequency >= 500 or magnitude >= 7.0:
                risk = "High"

            elif frequency >= 100 or magnitude >= 5.0:
                risk = "Medium"

            else:
                risk = "Low"

            risk_levels.append(risk)

        # Add risk classifications to the statistics table
        results["Risk Level"] = risk_levels

        return results       
if __name__ == "__main__":

    try:
        # Load the cleaned earthquake dataset
        data = pd.read_csv("cleaned_earthquakes.csv")

        analyzer = SeismicAnalyzer(data)
        analyzer.display_summary()
        # Calculate and display regional statistics
        results = analyzer.calculate_statistics()

        print("\nRegional Earthquake Statistics:")
        print(results.head(10).to_string(index=False))
        # Classify regional seismic risk
        risk_results = analyzer.classify_risk()

        print("\nRegional Seismic Risk Classification:")
        print(risk_results[
            ["Region", "Frequency", "Highest Magnitude", "Risk Level"]
        ].head(10).to_string(index=False))

        # Generate earthquake visualizations
        create_visualizations(
            pd.read_csv("cleaned_earthquakes.csv"),
            risk_results
        )
                # Export regional statistics and risk classifications
        try:
            statistics = analyzer.calculate_statistics()

            statistics.to_csv(
                "regional_statistics.csv", index=False
            )

            risk_results.to_csv(
                "regional_risk_summary.csv", index=False
            )

            print("Results exported successfully.")

        except PermissionError:
            print("Error: Permission denied when saving files.")

        except OSError as error:
            print("Error exporting results:", error)
            
    except FileNotFoundError:
        print("Error: Cleaned earthquake file not found.")

    except pd.errors.EmptyDataError:
        print("Error: Earthquake dataset is empty.")

    except KeyError as error:
        print("Error: Missing required column:", error)

        