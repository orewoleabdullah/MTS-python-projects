# Student Performance Analysis System

## Overview

This project analyzes student test performance using **Python, NumPy, Pandas, and Matplotlib**. The notebook explores a dataset of 1,000 students, calculates subject-level statistics, identifies top and bottom performers, groups students by average score, and visualizes the results.

## Dataset

The project uses `StudentsPerformance.csv`, which contains 1,000 rows and the following columns:

- `gender`
- `race/ethnicity`
- `parental level of education`
- `lunch`
- `test preparation course`
- `math score`
- `reading score`
- `writing score`

The dataset contains no missing values.

## Analysis Performed

- Loads and previews the CSV data
- Checks dataset shape, columns, and missing values
- Generates descriptive statistics
- Calculates mean, maximum, minimum, and standard deviation for each subject using NumPy
- Creates an `Average Score` column using Pandas
- Finds the students with the highest and lowest average scores
- Assigns each student to a performance category:
  - `Excellent`: average score >= 80
  - `Good`: average score >= 70
  - `Average`: average score >= 50
  - `Needs Improvement`: average score below 50
- Creates visualizations:
  - Bar chart of average scores by subject
  - Pie chart of performance categories
  - Histogram of student average scores
- Summarizes the main findings

## Technologies

- Python 3
- NumPy
- Pandas
- Matplotlib
- Google Colab

## Project Structure

```text
Student Performance Analysis/
|-- Student_Performance_Analysis_Sysytem_.ipynb
|-- StudentsPerformance.csv
`-- README.md
```

## Getting Started

### 1. Install Python dependencies

```bash
pip install numpy pandas matplotlib
```

### 2. Open the project in Google Colab

Upload `Student_Performance_Analysis_Sysytem_.ipynb` and `StudentsPerformance.csv` to Google Colab.

Keep `StudentsPerformance.csv` in the same folder as the notebook so that this line works:

```python
df = pd.read_csv("StudentsPerformance.csv")
```

## Running in Google Colab

1. Upload both the notebook and `StudentsPerformance.csv`.
2. Place the CSV in the Colab working directory.
3. Run the notebook cells from top to bottom.

## Key Findings

The observed average scores for the three subjects are approximately:

- Mathematics: 66.09
- Reading: 69.17
- Writing: 68.05

Students perform best on average in reading, while mathematics has the lowest average score. The notebook also identifies the highest and lowest overall performers and visualizes how students are distributed across the performance categories.

## Author

Abdullah Orewole for MTS Pre Summit Bootcamp '26
