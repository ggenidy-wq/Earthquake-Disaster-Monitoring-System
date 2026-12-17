Earthquake and Disaster Monitoring and Seismic Risk Analysis System

Project Authors:

Munachimso Nwadukwe [20030600] [mnwadukw@stevens.edu]

Gloria-Anastasia Genidy [20031773] [ggenidy@stevens.edu] 

Main Contribution of Each Member

- Munachimso :
- Gloria : 

**1. Project Description**

This project analyzes real earthquake data obtained from the United States Geological Survey (USGS) Earthquake Catalog. The program cleans earthquake records, organizes earthquakes by geographical region, calculates statistical information, classifies regional seismic risk, and generates visualizations.

The purpose of this project is to demonstrate how Python programming and data analysis can be used to better understand earthquake activity around the world.

Intended Users: Students, researchers, anyone who wants a clear regional summary of historical earthquake activity.

Functionalities
  1. Data loading and cleaning:reads earthquakes.csv, removes missing values, invalid coordinates, invalid magnitudes (keeps 4 to 10), and duplicate records, then saves cleaned_earthquakes.csv.
2. Regional grouping: converts every record into an Earthquake object and groups the objects by region.
3. Statistics: frequency, average, median, highest, lowest magnitude, and standard deviation per region.
4. Risk classification: Low, Medium, or High, based on frequency and highest magnitude (rules below).
5. Extra analysis: count of earthquakes of magnitude 6.0 or higher, top N strongest earthquakes, and regions that are both highly active and have strong earthquakes.
6. Exports and visualizations: two result CSV files and four PNG graphs.

Risk Classification Rules

Risk Level | Rule
High       | frequency>=500 or highest magnitude >= 7.0
Medium     | frequency>=100 or highest magnitude >= 5.0
Low        | everything else 


**2. Project File and Module Structure**

main.ipynb                  MAIN PROGRAM (run this)
main.py                     Optional script version of the main program
data_processing.py          Module: load_data(), clean_data()
earthquake.py               Module: Earthquake class
seismic_analyzer.py         Module: SeismicAnalyzer class
visualization.py            Module: create_visualizations()
test_seismic_analyzer.py    Pytest unit tests
earthquakes.csv             INPUT: original USGS dataset
cleaned_earthquakes.csv     OUTPUT: cleaned dataset
regional_statistics.csv     OUTPUT: statistics per region
regional_risk_summary.csv   OUTPUT: statistics plus risk level
magnitude_distribution.png  OUTPUT: graph 1
regional_frequency.png      OUTPUT: graph 2
earthquake_locations.png    OUTPUT: graph 3
risk_distribution.png       OUTPUT: graph 4
requirements.txt            Dependencies
README.md
File	Description
main.ipynb	Main program. Runs the complete analysis and displays the results and graphs.
main.py	Optional script version of the same analysis (python main.py).
data_processing.py	Loads, cleans, and saves earthquake data.
earthquake.py	Defines the Earthquake class.
seismic_analyzer.py	Defines the SeismicAnalyzer class: statistics and regional risk classification.
visualization.py	Generates the four earthquake graphs.
test_seismic_analyzer.py	Contains the Pytest unit tests.
earthquakes.csv	Original USGS earthquake dataset.
cleaned_earthquakes.csv	Cleaned earthquake dataset.
regional_statistics.csv	Statistical results by region.
regional_risk_summary.csv	Regional risk classification results.

How the pieces connect: main.ipynb imports load_data and clean_data from data_processing.py, builds a SeismicAnalyzer (which creates one Earthquake object for each cleaned record), then passes the results to create_visualizations in visualization.py. test_seismic_analyzer.py tests Earthquake and SeismicAnalyzer.

**3. Dependencies, Environment, and Kernel**
Libraries: pandas, matplotlib, pytest, jupyter, ipykernel
Jupyter kernel: earthquake-env (display name "Python (earthquake-env)"), created from the virtual environment below. "Python 3 (ipykernel)" also works if the virtual environment is activated before starting Jupyter.

requirements.txt contains:

pandas
matplotlib
pytest
jupyter
ipykernel
Installation on Windows



**4. Step-by-Step Instructions to Run the Program**
Complete the installation in Section 3 first. All commands run from inside the project folder.

Open a terminal (Command Prompt/PowerShell on Windows, Terminal on Mac) and cd into the project folder.
Activate the virtual environment:
Windows: venv\Scripts\activate
Mac: source venv/bin/activate
Start Jupyter Notebook: jupyter notebook
In the browser window that opens, click main.ipynb.
Select the kernel: menu Kernel > Change kernel > Python (earthquake-env). In VS Code, click the kernel picker in the top right and choose earthquake-env.
Run everything: menu Kernel > Restart & Run All (VS Code: Run All).
Wait for all cells to finish. The notebook prints the cleaning summary, the top regional statistics, the risk classification table, the count of earthquakes of magnitude 6.0 or higher, the top 3 strongest earthquakes, and the high-activity regions. It displays the four graphs.
Confirm that these files were created or updated in the project folder: cleaned_earthquakes.csv, regional_statistics.csv, regional_risk_summary.csv, magnitude_distribution.png, regional_frequency.png, earthquake_locations.png, risk_distribution.png.
Run the unit tests: python -m pytest -v (Mac: python3 -m pytest -v). All 5 tests should pass.

Optional: run the same analysis as a script with python main.py (Mac: python3 main.py).

**5. Data Cleaning**
The program cleans the original dataset by:

Removing missing required values.
Converting numerical columns to numeric data types.
Converting earthquake dates to datetime values.
Removing invalid geographical coordinates.
Selecting earthquake magnitudes between 4 and 10.
Removing duplicate records.
Saving the cleaned dataset to a new CSV file.

**6. Statistical Analysis**
The program calculates the following information for each geographical region:

Earthquake frequency
Average magnitude
Median magnitude
Highest magnitude
Lowest magnitude
Standard deviation

These statistics help identify differences in earthquake activity between regions.

**7. Seismic Risk Classification**
Regions are classified into three categories: Low Risk, Medium Risk, and High Risk. The classifications are based on earthquake frequency and magnitude using simplified conditional rules (see the table in Section 1). They are intended for educational purposes and are not official seismic hazard assessments or predictions of future earthquakes.

**8. Data Visualizations**
The program generates four visualizations using Matplotlib and saves them automatically as PNG files:

Earthquake magnitude distribution (magnitude_distribution.png)
Top 10 regions by earthquake frequency (regional_frequency.png)
Geographical earthquake location scatter plot (earthquake_locations.png)
Regional seismic risk distribution (risk_distribution.png)

**9. Part 1 Requirements Mapping**
#	Requirement	Where it is met
1	Two classes with a relationship	Earthquake (earthquake.py) and SeismicAnalyzer (seismic_analyzer.py). Composition: SeismicAnalyzer holds a list of Earthquake objects in self.earthquakes. Both have constructors, attributes, methods, and instance objects.
2	Two meaningful functions	load_data() and clean_data() in data_processing.py; create_visualizations() in visualization.py; main() in main.py
3	Two advanced libraries	pandas (loading, cleaning, tables, statistics, CSV export) and matplotlib (histogram, bar chart, scatter map, pie chart)
4	Two exception scenarios and two Pytest tests	Exceptions: FileNotFoundError, EmptyDataError, ParserError in load_data(); KeyError, TypeError, OSError in clean_data(); ValueError for an invalid magnitude or coordinates in Earthquake (bad rows are skipped by SeismicAnalyzer). Tests: 5 tests in test_seismic_analyzer.py covering statistics, risk classification, comparison and __str__, invalid magnitude, and single-earthquake regions.
5	Data I/O	Reads earthquakes.csv; writes cleaned_earthquakes.csv, regional_statistics.csv, regional_risk_summary.csv, and four PNG files
6	Two loops and two if statements	for loops over records in SeismicAnalyzer.__init__, group_by_region, calculate_statistics, and classify_risk; if/elif/else risk rules in classify_risk; if checks in group_by_region and clean_data
7	Two mutable and two immutable types	Mutable: list (self.earthquakes), dict (self.regions), set (region sets). Immutable: float, str, tuple (Earthquake.coordinates)
8	__str__ and another operator overload	Earthquake.__str__ and Earthquake.__lt__ (compares by magnitude; also makes max(self.earthquakes) work)
9	Docstrings, headers, comments	Every module has a header docstring; every class and function has a docstring directly under its definition; comments explain design decisions
10	__name__	if __name__ == "__main__": in main.py, earthquake.py, data_processing.py, and seismic_analyzer.py

**10. Part 2 Components (Four or More Required)**

This project includes five of the Part 2 components:

List comprehension: magnitudes = [quake.magnitude for quake in earthquakes] in SeismicAnalyzer.calculate_statistics()
Built-in library/module: the statistics module (mean, median, stdev) in seismic_analyzer.py
Generator expression: sum(1 for quake in self.earthquakes if quake.magnitude >= threshold) in SeismicAnalyzer.count_major_earthquakes()
Special function (lambda with sorted): sorted(self.earthquakes, key=lambda quake: quake.magnitude, reverse=True) in SeismicAnalyzer.top_earthquakes()
Set operations: intersection frequent & strong of two sets of region names in SeismicAnalyzer.high_activity_strong_regions()

**11. Grading Rubric Mapping**
Program correctness: the notebook runs from top to bottom and produces the results in Section 12. Invalid or missing files, empty files, missing columns, and impossible magnitudes or coordinates are handled with try/except and informative messages. Regions with a single earthquake are handled (standard deviation is set to 0).
Part 1 and Part 2 requirements: see Sections 9 and 10.
Code structure: the main program is main.ipynb; the classes and functions are divided into four .py modules.
Names and formatting: descriptive snake_case functions and variables and CapWords class names (Earthquake, SeismicAnalyzer).
Docstrings and comments: module headers, class and function docstrings, and explanatory comments throughout.
Logical program flow: load, clean, analyze, classify, export, visualize. Each step lives in one module, and main.ipynb only connects them.
README and video: this file, plus the project video linked at the top.

**12. Results**
The program successfully processed 18,350 valid earthquake records and identified 256 regional groupings.
The strongest earthquake identified in the dataset had a magnitude of 8.8.
The program successfully generated regional statistics, risk classifications, CSV output files, and four visualizations.
All 5 unit tests passed successfully.

**13. Limitations and Future Improvements**  
The program uses historical earthquake records and simplified risk classification rules. The results depend on the selected dataset, magnitude range, and geographical grouping method.
The "region" of each earthquake is the text after the last comma in the USGS place field, so some regions are countries, some are US states, and some are named ocean areas (for example "Fiji region" or "Mid-Atlantic Ridge"). The 256 regional groupings are therefore not equal geographic regions.
Future improvements could include real-time earthquake monitoring, monthly earthquake trends, interactive maps, a better region-grouping method, and more advanced seismic hazard analysis.

**14. Conclusion**
This project demonstrates how Python can be used to process real-world scientific data, perform statistical analysis, and communicate results through visualizations. It combines object-oriented programming, data processing, exception handling, testing, and file management into one application.

**15. Data Source**

United States Geological Survey (USGS) Earthquake Catalog

https://earthquake.usgs.gov/earthquakes/search/

## Project Video

The following video presents our project introduction, live demonstration, and explanation of the seismic analysis results

[Watch Our Project Demonstration](https://youtu.be/oF8A3C6lOoQ) 
