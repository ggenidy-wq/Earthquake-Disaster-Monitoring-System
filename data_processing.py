"""
Earthquake and Disaster Monitoring System
Data Processing Module

This module loads, cleans, and saves earthquake data
from the USGS Earthquake Catalog.
"""

import pandas as pd


def load_data(filename="earthquakes (5).csv"):
    """Load earthquake records from a CSV file."""
    try:
        data = pd.read_csv(filename)
        print("Earthquake data loaded successfully.")
        return data

    except FileNotFoundError:
        print("Error: Earthquake data file not found.")

    except pd.errors.EmptyDataError:
        print("Error: The CSV file is empty.")

    except pd.errors.ParserError:
        print("Error: Unable to read the CSV file.")

    return None


def clean_data(data):
    """Clean missing and invalid earthquake records."""
    try:
        data = data.copy()

        # Select the columns needed for analysis
        columns = ["time", "latitude", "longitude",
                   "depth", "mag", "place"]

        data = data[columns]

        # Convert numerical columns to numeric values
        for column in ["latitude", "longitude", "depth", "mag"]:
            data[column] = pd.to_numeric(
                data[column], errors="coerce"
            )

        # Convert earthquake times to datetime values
        data["time"] = pd.to_datetime(
            data["time"], errors="coerce", utc=True
        )

        # Remove records with missing required values
        data = data.dropna(subset=columns)

        # Remove invalid geographical coordinates
        data = data[data["latitude"].between(-90, 90)]
        data = data[data["longitude"].between(-180, 180)]

        # Remove invalid magnitude values
        data = data[data["mag"].between(4, 10)]

        # Remove duplicate records
        data = data.drop_duplicates()

        # Reset the row index
        data = data.reset_index(drop=True)

        # Save the cleaned earthquake records
        data.to_csv("cleaned_earthquakes.csv", index=False)

        print("Data cleaning completed.")
        print("Total valid records:", len(data))

        return data

    except KeyError as error:
        print("Error: Missing required column:", error)

    except TypeError as error:
        print("Error: Invalid data type:", error)

    except OSError as error:
        print("Error saving cleaned data:", error)

    return None


if __name__ == "__main__":
    data = load_data()

    if data is not None:
        cleaned_data = clean_data(data)

        if cleaned_data is not None:
            print(cleaned_data.head())
