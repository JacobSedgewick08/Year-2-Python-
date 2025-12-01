import matplotlib.pyplot as plt
import pandas as pd

### BAR CHART FUNCTION FOR AVERAGE SCRREN TIME ALL USERS ###

def main():
    dataframe = pd.read_csv("screen_time_large_dataset.csv")

    # Average screen time per user
    user_avg = dataframe.groupby("user_id")["screen_time_minutes"].mean()

    # Plot bar chart
    user_avg.plot(kind="bar", figsize=(10,6), title="Average Screen Time per User")
    plt.xlabel("User ID")
    plt.ylabel("Average Screen Time (minutes)")
    plt.xticks(rotation=45)
    plt.grid(True)
    plt.show()


def one_user():
    dataframe = pd.read_csv("screen_time_large_dataset.csv")
 
    user1_data = dataframe[dataframe['user_id'] == 'user1']
 
    daily_avg = user1_data.groupby('date')['screen_time_minutes'].mean()
   
    daily_avg.plot(kind='line', figsize=(10,6), title='Daily Screen Time for user1')
    plt.xlabel('Date')
    plt.ylabel('Minutes')
    plt.grid(True)
    plt.show()
 


dataframe = pd.read_csv("screen_time_large_dataset.csv")
user_avg = dataframe.groupby("user_id")["screen_time_minutes"].mean()

max_user = user_avg.idxmax()
max_value = user_avg.max()

print("The user with the most screen time is", max_user, max_value,"Minutes")

min_user = user_avg.idxmin()
min_value = user_avg.min()

print("The user with the least screen time is", min_user, min_value,"Minutes")