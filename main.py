"""Main program for the earthquake monitoring and seismic risk analysis system."""

import pandas as pd
from seismic_analyzer import SeismicAnalyzer
from visualization import create_visualizations
from data_processing import load_data, clean_data

def main():
    # Load and clean the original earthquake data
    data = load_data("earthquakes.csv")

    if data is None:
        return

    cleaned_data = clean_data(data)

    if cleaned_data is None:
        return
    """Execute the earthquake analysis and generate results."""

    print("Earthquake Monitoring and Seismic Risk Analysis")
    print("=" * 50)

    try:
        # Load the cleaned earthquake dataset
        data = pd.read_csv("cleaned_earthquakes.csv")

        print("Total earthquake records:", len(data))

        # Create the seismic analyzer
        analyzer = SeismicAnalyzer(data)

        # Calculate regional statistics
        statistics = analyzer.calculate_statistics()

        # Classify regional seismic risk
        risk_results = analyzer.classify_risk()

        # Display the regional statistics
        print("\nRegional Earthquake Statistics:")
        print(statistics.head(10).to_string(index=False))

        # Display the regional risk classifications
        print("\nRegional Seismic Risk Classification:")
        print(risk_results[
            ["Region", "Frequency", "Highest Magnitude", "Risk Level"]
        ].head(10).to_string(index=False))

        # Export the results to CSV files
        statistics.to_csv("regional_statistics.csv", index=False)
        risk_results.to_csv("regional_risk_summary.csv", index=False)

        # Generate all four graphs
        create_visualizations(data, risk_results)

        print("\nAnalysis completed successfully.")
        print("All results and visualizations have been saved.")

    except FileNotFoundError:
        print("Error: Earthquake dataset was not found.")

    except ValueError as error:
        print("Error: Invalid earthquake data:", error)

    except KeyError as error:
        print("Error: Missing required column:", error)

    except OSError as error:
        print("File operation error:", error)


# Run the program only when executed directly
if __name__ == "__main__":
    main()
