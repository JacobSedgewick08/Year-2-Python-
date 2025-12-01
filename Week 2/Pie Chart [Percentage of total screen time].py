import matplotlib.pyplot as plt
import pandas as pd


df = pd.read_csv("screen_time_large_dataset.csv")

# Convert date column to datetime (your format is DD/MM/YYYY)
df["date"] = pd.to_datetime(df["date"], format="%d/%m/%Y")

# Extract weekday name
df["weekday"] = df["date"].dt.day_name()

# Group total screen time by weekday
weekday_totals = df.groupby("weekday")["screen_time_minutes"].sum()

# Order weekdays properly
weekday_order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
weekday_totals = weekday_totals.reindex(weekday_order)

# Plot pie chart
plt.figure(figsize=(7,7))
plt.pie(
    weekday_totals,
    labels=weekday_totals.index,
    autopct='%1.1f%%',
    startangle=90
)

plt.title("Percentage of Total Screen Time by Weekday")
plt.show()

print(weekday_totals)


df = pd.read_csv("screen_time_large_dataset.csv")
user_data=df.groupby('user_id')['screen_time_minutes']
user_data.plot(kind='hist',figsize=(10,6), title="screen time distribution")
plt.xlabel('')
plt.ylabel('')
plt.grid(False)
plt.show()




def main():
    df=pd.read_csv("screen_time_large_dataset.csv")
    df['date']=pd.to_datetime(df['date'],dayfirst=True)
    df['day_type']=df['date'].dt.weekday.apply(lambda x: 'weekday' if x <5 else 'weekend')
   
 
 
    avg_time_by_day_type = df.groupby('day_type')['screen_time_minutes'].mean()
   
    print("\nAverage screen time (minutes) per entry by day type:")
    print(avg_time_by_day_type)
    avg_time_by_day_type.plot(kind='bar',figsize=(10,6),title="weekday vs weekend screen time")
    plt.xlabel('')
    plt.ylabel('')
    plt.grid(False)
    plt.show()


import pandas as pd
import matplotlib.pyplot as plt

dataframe = pd.read_csv("screen_time_large_dataset.csv")

user_avg = dataframe.groupby("user_id")["screen_time_minutes"].mean()
user_avg.plot(kind="bar", figsize=(10,6), title="Average Screen Time per User")
plt.xlabel("User ID")
plt.ylabel("Average Screen Time (minutes)")
plt.xticks(rotation=45)
plt.grid(True)
plt.show()

df = pd.read_csv("screen_time_large_dataset.csv")
user_data=df.groupby('date')['screen_time_minutes'].mean()
user_data.plot(kind='line',figsize=(10,6), title="screen time each day")
plt.xlabel('')
plt.ylabel('')
plt.grid(False)
plt.show()

