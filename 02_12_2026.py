#---------------------------------Linear Regression----------------------------------
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression

df = pd.read_csv("delivery.csv")
X = df[["distance_km","items","rain"]]
y = df["delivery_minutes"]

model = LinearRegression()
model.fit(X,y)

distance = int(input("enter the distance in km "))
itemss = int(input("enter the items you have ordered "))
rainss = int(input("enter if it is raining or not (0 for YES, 1 for NO) "))

ans = pd.DataFrame([[distance,itemss,rainss]], columns = ["distance_km","items","rain"])

print(round(model.predict(ans)[0],2))

m_c = int(input("if you want to see intercept and coeffiecient (1 for YES, 0 for NO)"))

if m_c == 1:
    print(round(model.coef_[0],2),round(model.intercept_,2))
else:
    pass






