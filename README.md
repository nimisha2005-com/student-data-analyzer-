📊 CSV Data Analyzer (Python)
📌 Project Description

The CSV Data Analyzer is a Python-based command-line project that reads data from a CSV file and performs basic data analysis operations such as viewing dataset structure, calculating statistical summaries, filtering data, and visualizing results using graphs.

This project helps in understanding how real-world data stored in CSV files can be processed and analyzed efficiently using Python.

🎯 Objectives

To read and analyze CSV files using Python

To perform statistical operations on data

To filter meaningful information from large datasets

To visualize data for better understanding

🛠️ Technologies Used

Python 3

Pandas – for data analysis

Matplotlib – for data visualization

📁 Project Structure
CSV-Data-Analyzer/
│
├── students.csv
├── csv_data_analyzer.py
├── high_marks_students.csv
└── README.md

📄 Input File

The input file should be a CSV file containing tabular data.

Example: students.csv
Name,Age,Marks,Department
Anu,20,85,CS
Rahul,21,78,IT
Meera,19,92,CS
Akhil,22,65,EC

⚙️ How the Project Works

The program loads the CSV file using pandas

Displays basic information such as:

First few rows

Number of rows and columns

Column names

Performs statistical analysis (mean, min, max, etc.)

Checks for missing values

Filters records based on conditions (e.g., Marks > 80)

Saves filtered data into a new CSV file

Displays a bar graph for visualization

▶️ How to Run the Project
Step 1: Install required libraries
pip install pandas matplotlib

Step 2: Run the program
python csv_data_analyzer.py

📤 Output

Dataset summary displayed on the terminal

Filtered data saved as high_marks_students.csv

Bar graph showing student marks

📊 Sample Output

Shape of dataset: (4, 4)

Mean of Marks: 80

Filtered students with Marks > 80

Bar graph comparing students’ marks

✅ Applications

Student result analysis

Sales and finance data analysis

Healthcare and survey data analysis

Weather and AQI data analysis

🔮 Future Enhancements

Menu-driven interface

Support for multiple CSV files

User-selected column analysis

Advanced visualizations

👩‍💻 Author

Nimisha M S

📝 Conclusion

The CSV Data Analyzer is a simple yet powerful project that demonstrates how Python can be used for data analysis and visualization. It is suitable for students, beginners in data science, and academic mini-projects.
