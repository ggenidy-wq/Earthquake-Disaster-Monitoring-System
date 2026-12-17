# Earthquake and Disaster Monitoring and Seismic Risk Analysis System

## Project Authors:

Munachimso Nwadukwe
Stevens ID: [20030600] 
Email: [mnwadukw@stevens.edu]

Gloria-Anastasia Genidy 
Stevens ID: [20031773] 
Email: [ggenidy@stevens.edu] 

### Main Contribution of Each Member

## Munachimso : 
- Developed the earthquake data loading and cleaning functions
- Implemented the Earthquake class and data validation
- Developed and integrated the main Jupyter Notebook
- Contributed to program debugging, testing, and GitHub documentation

## Gloria : 
- Developed the SeismicAnalyzer class and regional statistical analysis
- Implemented seismic risk classification
- Developed earthquake data visualization using Matplotlib
- Contributed to unit testing, debugging, and project documentation

## Shared Contributions 
- Project planning and design
- Dataset selection and analysis
- Program integration and verification
- Project video preparation and demonstration
- Final review and GitHub repository management
  
## 1. Project Description

This project analyzes real earthquake data obtained from the United States Geological Survey (USGS) Earthquake Catalog. The program cleans earthquake records, organizes earthquakes by geographical region, calculates statistical information, classifies regional seismic risk, and generates visualizations.

The purpose of this project is to demonstrate how Python programming and data analysis can be used to better understand earthquake activity around the world.

### Intended Users: Students, researchers, anyone who wants a clear regional summary of historical earthquake activity.

### Project Functionalities
  1. Load and clean earthquake records
  2. Organize earthquake objects by geographical region
  3. Calculate regional earthquake statistics
  4. Classify regional seismic risk
  5. Identify the strongest earthquakes
  6. Count earthquakes with magnitudes of 6.0 or higher
  7. Identify  regions with frequent and strong earthquakes
  8. Export statistical results to CSV files
  9. Generate four data visualizations

### Risk Classification Rules

Risk Level | Rule
|---|---|
High       | frequency>=500 or highest magnitude >= 7.0
Medium     | frequency>=100 or highest magnitude >= 5.0
Low        | everything else 


## 2. Project File and Module Structure

main.ipynb                  MAIN PROGRAM (run this)
main.py                     Optional script version of the main program
data_processing.py          Loads, cleans, and saves earthquake records 
visualization.py            Generates four earthquake visualizations 
test_seismic_analyzer.py    Contains two Pytest unit tests 
earthquakes (5).csv         Original USGS earthquake dataset 
cleaned_earthquakes.csv     Cleaned earthquake dataset 
regional_statistics.csv     Regional statistical results 
regional_risk_summary.csv   Regional risk classification results 
magnitude_distribution.png  Earthquake magnitude histogram 
regional_frequency.png      Regional earthquake frequency bar chart 
earthquake_locations.png    Geographical earthquake scatter plot 
earthquake.py               Defines the Earthquake class
seismic_analyzer.py         Performs statistical and risk analysis
risk_distribution.png       Regional seismic risk pie chart 
README.md                   Project documentation and execution instructions 


How the pieces connect: main.ipynb imports load_data and clean_data from data_processing.py, builds a SeismicAnalyzer (which creates one Earthquake object for each cleaned record), then passes the results to create_visualizations in visualization.py. test_seismic_analyzer.py tests Earthquake and SeismicAnalyzer.

## 3. Dependencies, Environment, and Kernel

Python Version: 3.12 

Required Libraries
-pandas
-matplotlib
-pytest
-jupyter
-ipykernel

The program also uses Python's built- in statistics module
Jupyter Kernel: Python 3 (ipykernel)


## 4. Installation and Execution Instructions

1. Install Python 3.12.
2. Download the GitHub repository using Code > Download ZIP.
3. Extract the ZIP file.
4. Open Command Prompt on Windows or Terminal on macOS inside the extracted project folder.

### Windows

Run:

```bash
py -3.12 -m venv venv
venv\Scripts\activate
python -m pip install pandas matplotlib pytest jupyter ipykernel
jupyter notebook
```

### macOS

Run:

```bash
python3.12 -m venv venv
source venv/bin/activate
python -m pip install pandas matplotlib pytest jupyter ipykernel
jupyter notebook
```

### Running the Notebook

1. Open main.ipynb.
2. Select the Python 3 (ipykernel) kernel associated with the Python 3.12 environment.
3. Select Kernel > Restart and Run All.
4. Wait for all cells to finish executing.
5. Review the statistical results, risk classifications, and four graphs.

Ensure that earthquakes (5).csv and all Python modules are located in the same folder as main.ipynb.

### Running the Python Script

Alternatively, execute:

```bash
python main.py
```

### Running Unit Tests

Execute:

```bash
python -m pytest -v
```

Both unit tests should pass.

## 5. Part 1 Requirements Mapping

| Requirement | Implementation |
|---|---|
| Two meaningful classes  | Earthquake and SeismicAnalyzer. Composition is demonstrated through SeismicAnalyzer storing Earthquake objects. |
| Two meaningful functions | load_data(), clean_data(), create_visualizations(), and main(). |
| Two advanced libraries | pandas and matplotlib. |
| Exception handling and testing | FileNotFoundError, EmptyDataError, ValueError, KeyError, TypeError, and other exceptions are handled. Two Pytest tests verify statistics and risk classification. |
| Data input and output | Reads earthquakes (5).csv and generates CSV files and PNG graphs. |
| Two loops and two conditional statements | Used throughout data processing, regional grouping, statistical analysis, and risk classification. |
| Mutable and immutable data types | Mutable: lists, dictionaries, and sets. Immutable: strings, floats, and tuples. |
| Operator overloading | Earthquake.__str__() and Earthquake.__lt__(). |
| Documentation | Module headers, function and class docstrings, and meaningful comments. |
| Use of __name__ | Used in main.py, earthquake.py, data_processing.py, and seismic_analyzer.py. |

## 6. Part 2 Requirements Mapping

The project implements five Part 2 programming components.

| Component | Implementation |
|---|---|
| List comprehension | Creates a list of magnitudes in calculate_statistics(). |
| Built-in module | Uses statistics for mean, median, and standard deviation. |
| Generator expression | Counts major earthquakes in count_major_earthquakes(). |
| Special function | Uses lambda with sorted() in top_earthquakes(). |
| Set operations | Uses set intersection in high_activity_strong_regions(). |

## 7. Grading Rubric Mapping

| Criterion | Implementation |
|---|---|
| Program correctness | Processes earthquake data and generates statistical results and visualizations. |
| Part 1 requirements | Addressed in Section 5. |
| Part 2 requirements | Addressed in Section 6. |
| Code structure | Main notebook supported by separate Python modules. |
| Naming and formatting | Descriptive names and consistent Python naming conventions. |
| Documentation | Docstrings, module headers, and meaningful comments. |
| Logical program flow | Load, clean, analyze, classify, export, and visualize. |
| README completeness | Project description, dependencies, instructions, contributions, and requirement mappings. |
| Project pitch and live demonstration | Provided through the linked project video. |

## 8. Results

- Valid earthquake records: 18,350
- Regional groupings: 256
- Highest earthquake magnitude: 8.8
- Visualizations generated: 4
- Unit tests passed: 2


## 9. Data Source

United States Geological Survey (USGS) Earthquake Catalog

https://earthquake.usgs.gov/earthquakes/search/

## 10. Project Video

The following video presents our project introduction, live demonstration, and explanation of the seismic analysis results

[Watch Our Project Demonstration](https://youtu.be/oF8A3C6lOoQ) 
