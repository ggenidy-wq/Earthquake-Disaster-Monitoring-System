"""Main program for the earthquake monitoring and seismic risk analysis system."""

from seismic_analyzer import SeismicAnalyzer
from visualization import create_visualizations
from data_processing import load_data, clean_data


def main():
    """Execute the earthquake analysis and generate results."""
    
    print("Earthquake Monitoring and Seismic Risk Analysis")
    print("=" * 50)
    
    # Load and clean the original earthquake data
    data = load_data("earthquakes (5).csv")
    if data is None:
        return

    cleaned_data = clean_data(data)
    if cleaned_data is None:
        return

    try:
        print("Total earthquake records:", len(cleaned_data))

        # Create the seismic analyzer 
        analyzer = SeismicAnalyzer(cleaned_data)

        stats_table = analyzer.calculate_statistics()
        risk_results = analyzer.classify_risk()

        # Display the regional statistics
        print("\nRegional Earthquake Statistics:")
        print(stats_table.head(10).to_string(index=False))

        # Display the regional risk classifications
        print("\nRegional Seismic Risk Classification:")
        print(risk_results[
            ["Region", "Frequency", "Highest Magnitude", "Risk Level"]
        ].head(10).to_string(index=False))

        print("\nEarthquakes with magnitudes 6.0 or higher:",
              analyzer.count_major_earthquakes())

        print("\nTop 3 strongest earthquakes:")
       
        for quake in analyzer.top_earthquakes(3):
            print(quake)

        print("\nHigh-activity regions with strong earthquakes:",
              sorted(analyzer.high_activity_strong_regions()))

        # Export the results to CSV files
        stats_table.to_csv("regional_statistics.csv", index=False)
        risk_results.to_csv("regional_risk_summary.csv", index=False)

        # Generate all four graphs
        create_visualizations(cleaned_data, risk_results)

        print("\nAnalysis completed successfully.")
        print("All results and visualizations have been saved.")


    except ValueError as error:
        print("Error: Invalid earthquake data:", error)

    except KeyError as error:
        print("Error: Missing required column:", error)

    except OSError as error:
        print("File operation error:", error)


# Run the program only when executed directly
if __name__ == "__main__":
    main()
