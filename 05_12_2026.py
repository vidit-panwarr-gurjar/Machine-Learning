import pandas as pd

from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import OneHotEncode,StandardScaler,MinMaxScaler
from sklearn.model_selection import train_test_split


df = pd.read_csv("rides.csv")
df["mode"] = df["mode"].map({"reserved":1,"shared":0})
df["is_tourist"] = df["is_tourist"].map({"yes":1,"no":0})
X = df.drop(columns = "fare_rs")
y = df["fare_rs"]

X_train,X_test,y_train,y_test = train_test_split(X,y,train_size=0.8,random_state=42)
encode = ["vehicel","time_of_the_day"]
enc = OneHotEncode(drop = "first", sparse_output = False)
encode_train = enc.fit_transform(X_train[encode])
encode_test = enc.transform(X_test[encode])



print(df.head())