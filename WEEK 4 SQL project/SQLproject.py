import sqlite3 as sql
import pandas as pd

 ### Load Data Files ### 
activities = pd.read_csv("activities.csv")
checkins = pd.read_csv("checkins.csv")
sessions = pd.read_csv("sessions.csv")
subscriptions = pd.read_csv("subscriptions.csv")
users = pd.read_csv("users (5).csv")

## Create/Connect Database ### 
conn = sql.connect("database.db")

### Loads data to SQLite ###
activities.to_sql("Activities", conn, if_exists="replace", index=False)
checkins.to_sql("Checkins", conn, if_exists="replace", index=False)
sessions.to_sql("Sessions", conn, if_exists="replace", index=False)
subscriptions.to_sql("Subscriptions", conn, if_exists="replace", index=False)
users.to_sql("Users", conn, if_exists="replace", index=False)


### getting the amount of rows in a table ### 

### Activities ### 
cursor = conn.cursor()

cursor.execute("SELECT COUNT (*) FROM Activities")
number_of_rows_activities = cursor.fetchone()[0]
print("The amount of rows in the activities column is", number_of_rows_activities)

### Check Ins ###
cursor.execute("SELECT COUNT (*) FROM Checkins")
number_of_rows_checkins = cursor.fetchone()[0]
print("The amount of rows in the check ins column is", number_of_rows_checkins)

### Sessions ### 
cursor.execute("SELECT COUNT (*) FROM Sessions")
number_of_rows_sessions = cursor.fetchone()[0]
print("The amount of rows in the session file is", number_of_rows_sessions)

### Subscriptions ### 
cursor.execute("SELECT COUNT (*) FROM Subscriptions")
number_of_rows_subscriptions = cursor.fetchone()[0]
print("The amount of rows in the ubscriptions file is", number_of_rows_subscriptions)

### Users ### 
cursor.execute("SELECT COUNT (*) FROM Users")
number_of_rows_users = cursor.fetchone()[0]
print("The amount of users on the system is", number_of_rows_users)

### Earliest Dates of sessions, activities and checkins ### 

### Activities ###
order_by_date = cursor.execute("SELECT MIN(date) FROM Activities")
earliest_date = order_by_date.fetchone()[0]
print("The earliest activity was", earliest_date)

### Sessions ### 
order_by_date_session = cursor.execute("SELECT MIN(start_ts) FROM Sessions")
earliest_date_session = order_by_date_session.fetchone()[0]
print("The earliest time was", earliest_date_session)

### Check ins ### 
order_by_date_checkin = cursor.execute("SELECT MIN(date) FROM Checkins")
earliest_date_checkin = order_by_date_checkin.fetchone()[0]
print("The earliest date was", earliest_date_checkin)

### Latest Dates of sessions, activties and checkins ### 

### Activties ###
latest_activity = cursor.execute("SELECT MAX(date) FROM Activities")
latest_activties = latest_activity.fetchone()[0]
print("The last Activity was", latest_activties)

### Session ### 
last_session = cursor.execute("SELECT MAX(end_ts) FROM Sessions")
latest_session = last_session.fetchone()[0]
print("The last session was", latest_session)

### Users ###
last_user = cursor.execute("SELECT MAX(date) FROM Checkins")
latest_user = last_user.fetchone()[0]
print("The last user used the site on", latest_user)

### % of users who have an active subscription ### 
cursor.execute("SELECT COUNT(*) FROM Subscriptions ")
total_users = cursor.fetchone()[0]

cursor.execute("SELECT COUNT (*) FROM Subscriptions WHERE end_date IS NOT NULL ")
active_users = cursor.fetchone()[0]

percentage = (active_users/total_users) * 100
print("The percentage of users who have an active subscription is", percentage)

### Screen Time Per User ###

