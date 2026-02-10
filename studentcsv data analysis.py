import pandas as pd
import matplotlib.pyplot as plt
file_name="student.csv"
data=pd.read_csv(file_name)
print("\n     CSV DATA ANALYSZER       ")
print("\n5 rows of data")
print(data.head(5))
print("\nshape of data (row and column)")
print(data.shape)
print("\ncolumn names")
print(data.columns.tolist())
print("\nstatistical summary")
print(data.describe())
print("\nmissing values")
print(data.isnull().sum())
print("\n student mark greater than 30")
high_mark=data[data["mark"]>30]
print(high_mark)
high_mark.to_csv("high_mark_to_csv_student.csv",index=False)
print("\nfiltered data saved as high_mark_to_csv_student.csv")


plt.bar(data["name"],data["mark"])
plt.xlabel("student")
plt.ylabel("mark")
plt.title("student mark analyser")
plt.show()