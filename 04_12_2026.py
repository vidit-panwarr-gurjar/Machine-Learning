#------------------------------------Machine Learning----------------------------------------------

import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import OneHotEncode,StandardScaler,MinMaxScaler
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split

rides = pd.read_csv("rides.csv")

rides["mode"] = rides["mode"].map({"reserved":1,"shared":0})
rides["is_tourist"] = rides["is_tourist"].map({"yes":1,"no":0})

X = rides.drop(columns="fare_rs")
y = rides["fare_rs"]
X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.2,random_state=42)

scal=["distance_m","people"]
encode=["vehichle","time_of_the_day"]

enc =OneHotEncode(drop="first",sparse_output=False)
scal_train=enc.fit_transform(X_train[scal])
scal_test=enc.transform(X_test[scal])


