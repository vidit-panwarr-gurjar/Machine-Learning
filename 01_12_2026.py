#----------Logistic_Regression---------------
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression

df = pd.read_csv("my_students.csv")
X = df[["hours_studied","attendance","prev_marks"]]
y = df["passed"]

model = LogisticRegression()

model.fit(X,y)

Hours_Studied = int(input("Enter the hours you have studied "))
Attendance = int(input("Enter your attendance "))
Previous_Marks = int(input("Enter your previous marks "))

ans = pd.DataFrame([[Hours_Studied,Attendance,Previous_Marks]],
                   columns = ["hours_studied","attendance","prev_marks"])

print("------------Answer--------------")

if model.predict(ans) == 1:
    print("Passed")
else:
    print("Failed")




