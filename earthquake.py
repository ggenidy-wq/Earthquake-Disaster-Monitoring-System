"""
Earthquake and Disaster Monitoring System
Earthquake Class Module

This module represents individual earthquake records
and allows earthquakes to be compared by magnitude.
"""


class Earthquake:
    """Represent an individual earthquake event."""

    def __init__(self, magnitude, location, depth,
                 date, latitude, longitude):
        """Initialize earthquake information."""

        self.magnitude = float(magnitude)
        self.location = str(location)
        self.depth = float(depth)
        self.date = date

        # Store geographical coordinates as a tuple
        latitude = float(latitude)
        longitude = float(longitude)

        # Reject physically impossible values
        if not 0 <= self.magnitude <=10:
            raise ValueError(f"Magnitude out of range: {self.magnitude}")
        if not (-90 <= latitude <= 90 and -180 <= longitude <= 180):
            raise ValueError(f"Invalid coordinates: {latitude}, {longitude}")

        self.coordinates = (latitude, longitude)

        # Extract the region from the location
        self.region = self.location.split(",")[-1].strip()

    def __str__(self):
        """Return a readable description of the earthquake."""

        return (
            f"Location: {self.location}, "
            f"Magnitude: {self.magnitude}, "
            f"Depth: {self.depth} km, "
            f"Date: {self.date}"
        )

    def __lt__(self, other):
        """Compare two earthquakes by magnitude."""

        return self.magnitude < other.magnitude


if __name__ == "__main__":

    # Create two sample earthquake objects
    earthquake1 = Earthquake(
        4.5, "California, USA", 10,
        "2025-03-10", 36.5, -120.5
    )

    earthquake2 = Earthquake(
        6.2, "Tokyo, Japan", 25,
        "2025-06-15", 35.6, 139.6
    )

    # Display earthquake information
    print(earthquake1)
    print(earthquake2)

    # Compare earthquake magnitudes
    print("Is earthquake 1 smaller than earthquake 2?")
    print(earthquake1 < earthquake2)

    # Display geographical regions
    print("Region 1:", earthquake1.region)
    print("Region 2:", earthquake2.region)
