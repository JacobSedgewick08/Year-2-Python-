import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv("sample_screen_time_data (1).csv")


user = input("Please enter your user")
filter_sample_1 = df[df["user_id"]==user].shape[0]

user_2 = input("Please enter your second user")
filter_sample_2 = df[df["user_id"]==user_2]

x=["first amount","Second amount"]
y=[user, user_2]

plt.bar(x,y,color=["cyan","orange"])
plt.show()