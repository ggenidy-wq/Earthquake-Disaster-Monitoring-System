"""Unit tests for earthquake statistics and risk classification."""

import pandas as pd
import pytest
from seismic_analyzer import SeismicAnalyzer


@pytest.fixture
def sample_data():
    """Create sample earthquake records for testing."""

    return pd.DataFrame({
        "time": ["2025-01-01", "2025-01-02"],
        "latitude": [35.0, 36.0],
        "longitude": [138.0, 139.0],
        "depth": [10.0, 20.0],
        "mag": [5.0, 7.0],
        "place": ["Tokyo, Japan", "Osaka, Japan"]
    })


def test_calculate_statistics(sample_data):
    """Verify that regional statistics are calculated correctly."""

    analyzer = SeismicAnalyzer(sample_data)
    results = analyzer.calculate_statistics()

    # Check the expected statistical values
    assert results.iloc[0]["Frequency"] == 2
    assert results.iloc[0]["Average Magnitude"] == 6.0
    assert results.iloc[0]["Median Magnitude"] == 6.0
    assert results.iloc[0]["Highest Magnitude"] == 7.0
    assert results.iloc[0]["Lowest Magnitude"] == 5.0


def test_classify_risk(sample_data):
    """Verify that a magnitude of 7.0 produces a high risk level."""

    analyzer = SeismicAnalyzer(sample_data)
    results = analyzer.classify_risk()

    # Check the expected risk classification
    assert results.iloc[0]["Risk Level"] == "High"