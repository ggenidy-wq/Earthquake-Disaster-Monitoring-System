Earthquake and Disaster Monitoring and Seismic Risk Analysis System

Project Authors:

Munachimso Nwadukwe [20030600] [mnwadukw@stevens.edu]

Gloria-Anastasia Genidy 

Main Contribution of Each Member

- Munachimso :
- Gloria : 

1. Project Description

This project analyzes real earthquake data obtained from the United States Geological Survey (USGS) Earthquake Catalog. The program cleans earthquake records, organizes earthquakes by geographical region, calculates statistical information, classifies regional seismic risk, and generates visualizations.

The purpose of this project is to demonstrate how Python programming and data analysis can be used to better understand earthquake activity around the world.

Intended Users: Students, researchers, anyone who wants a clear regional summary of historical earthquake activity.

Funactionalities
  1. **Data loading and cleaning:** reads earthquakes.csv, removes missing values, invalid coordinates, invalid magnitudes (keeps 4 to 10), and duplicate records, then saves cleaned_earthquakes.csv.
2.**** Regional grouping:**** converts every record into an Earthquake object and groups the objects by region.
3. **Statistics:** frequency, average, median, highest, lowest magnitude, and standard deviation per region.
4. **Risk classification:** Low, Medium, or High, based on frequency and highest magnitude (rules below).
5. **Extra analysis:** count of earthquakes of magnitude 6.0 or higher, top N strongest earthquakes, and regions that are both highly active and have strong earthquakes.
Exports and visualizations: two result CSV files and four PNG graphs.

**2. Required Libraries**

Pandas
Matplotlib
Pytest
To install the required libraries, run:

python -m pip install pandas matplotlib pytest

3. Project Files

File --> Description

main.py: Executes the complete program.

data_processing.py:  Loads, cleans, and saves earthquake data.

earthquake.py:  Defines the Earthquake class.

seismic_analyzer.py:  Calculates statistics and classifies regional risk.

visualization.py:  Generates earthquake graphs.

test_seismic_analyzer.py:  Contains unit tests.

earthquakes.csv:  Original USGS earthquake dataset.

cleaned_earthquakes.csv:  Cleaned earthquake dataset.

regional_statistics.csv:  Statistical results by region.

regional_risk_summary.csv:  Regional risk classification results.

4. How to Run the Program

Open a terminal inside the Earthquake_Project folder and run:

python main.py

The program automatically loads the earthquake dataset, cleans the records, performs statistical analysis, classifies regions, and saves the results and visualizations.

To run the unit tests, enter:

python -m pytest test_seismic_analyzer.py -v

5. Data Cleaning

The program cleans the original dataset by:

Removing missing required values.
Converting numerical columns to numeric data types.
Converting earthquake dates to datetime values.
Removing invalid geographical coordinates.
Selecting earthquake magnitudes between 4 and 10.
Removing duplicate records.
Saving the cleaned dataset to a new CSV file.
6. Statistical Analysis

The program calculates the following information for geographical regions:

Earthquake frequency
Average magnitude
Median magnitude
Highest magnitude
Lowest magnitude
Standard deviation
These statistics help identify differences in earthquake activity between regions.

7. Seismic Risk Classification

Regions are classified into three categories:

Low Risk
Medium Risk
High Risk
The classifications are based on earthquake frequency and magnitude using simplified conditional rules.

These classifications are intended for educational purposes and are not official seismic hazard assessments or predictions of future earthquakes.

8. Data Visualizations

The program generates four visualizations using Matplotlib:

Earthquake magnitude distribution.
Earthquake frequency by region.
Geographical earthquake location scatter plot.
Regional seismic risk distribution.
The visualizations are automatically saved as PNG image files.

9. Python Programming Requirements

Classes

The Earthquake and SeismicAnalyzer classes organize earthquake information and perform analysis.

Functions

Functions are used to load data, clean records, calculate statistics, classify risk, and generate visualizations.

Advanced Libraries

Pandas is used for data processing and statistical analysis. Matplotlib is used to generate visualizations.

Exception Handling and Testing

Try/except blocks handle file and data errors. Pytest is used to verify statistical calculations and risk classifications.

Data Input and Output

The program reads earthquake records from CSV files and exports cleaned data and analytical results to new CSV files.

Loops and Conditional Statements

Loops process earthquake records, while conditional statements validate information and classify regional risk.

Data Types

Lists, dictionaries, strings, numerical values, and tuples are used to organize and represent earthquake information.

Operator Overloading

The Earthquake class uses the __str__ method to display earthquake information and the __lt__ method to compare earthquake magnitudes.

Documentation

Module headers, docstrings, and comments explain the purpose and functionality of the program.

Main Program

The main.py file connects the project modules and executes the complete analysis using the main program guard.

10. Results

The program successfully processed 18,350 valid earthquake records and identified 256 regional groupings.

The strongest earthquake identified in the dataset had a magnitude of 8.8.

The program successfully generated regional statistics, risk classifications, CSV output files, and four visualizations.

Both unit tests passed successfully.

11. Limitations and Future Improvements

The program uses historical earthquake records and simplified risk classification rules. The results depend on the selected dataset, magnitude range, and geographical grouping method.

Future improvements could include real-time earthquake monitoring, monthly earthquake trends, interactive maps, and more advanced seismic hazard analysis.

12. Conclusion

This project demonstrates how Python can be used to process real-world scientific data, perform statistical analysis, and communicate results through visualizations. It combines object-oriented programming, data processing, exception handling, testing, and file management into one application.

13. Data Source

United States Geological Survey (USGS) Earthquake Catalog

https://earthquake.usgs.gov/earthquakes/search/

## Project Video

The following video presents our project introduction, live demonstration, and explanation of the seismic analysis results

[Watch Our Project Demonstration](https://youtu.be/oF8A3C6lOoQ) 
