import sqlite3 as sql
import pandas as pd 
import sys

 ### Create/Connect Database ### 
def get_connection():
    conn = sql.connect("database.db")
    return conn


conn = get_connection()
cursor = conn.cursor()
cursor.execute("""
        CREATE TABLE IF NOT EXISTS contacts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            address TEXT,
            phone TEXT,
            email TEXT
        )
    """)
conn.commit()
conn.close()
 ### Add Contacts ### 
def add_contacts():
    name = input("Please enter your name: ")
    address = input("Please enter your address")
    phone = input("Please enter your phone number: ")
    email = input("Please enter your email address: ")

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO contacts (name, address, phone, email) VALUES (?, ?, ?, ?)", (name, address, phone, email))
    conn.commit()
    conn.close()
    print("Contact addedd successfully")

 ### View Contacts ### 
def view_contacts():
    conn = get_connection()
    df = pd.read_sql_query("SELECT * FROM contacts", conn)
    print(df)
    conn.close()

 ### Delete Contacts ### 
def delete_contacts():
    contact_id = int(input("Please enter your contact ID that you would like to delete: "))
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM contacts WHERE id = ?", (contact_id,)) ### Views it as a tuple with one element ### 
    conn.commit()
    conn.close()
    print("Data Deleted successfully")

 ### Modify Contacts ### 
def modify_contacts():
    contact_id = int(input("Enter the contact ID you want to modify: "))

    conn = get_connection()
    cursor = conn.cursor()

    # Check if the contact exists
    cursor.execute("SELECT * FROM contacts WHERE id = ?", (contact_id,)) ### Views it as a tuple with one element ### 
    result = cursor.fetchone()

    if result:
        print(f"Current details:\nName: {result[1]}\nAddress: {result[2]}\nPhone: {result[3]}\nEmail: {result[4]}")
        print("Enter new details (leave blank to keep current value):")

        new_name = input("New name: ") or result[1]
        new_address = input("New address: ") or result[2]
        new_phone = input("New phone number: ") or result[3]
        new_email = input("New email address: ") or result[4]

        cursor.execute("""
            UPDATE contacts
            SET name = ?, address = ?, phone = ?, email = ?
            WHERE id = ?
        """, (new_name, new_address, new_phone, new_email, contact_id))

        conn.commit()
        print("Contact updated successfully.")
    else:
        print("No contact found with that ID.")

    conn.close()



def mainmenu():
    while True:
        print("------ Welcome to the main menu ------")
        choice = int(input("Would you like to:\n(1) Add a contact \n(2) View contacts \n(3) Delete Contacts \n(4) Modify Contacts \n(5) Exit System\n Please enter your choice here: "))
        if choice == 1:
            add_contacts()
        elif choice == 2:
            view_contacts()
        elif choice == 3:
            delete_contacts()
        elif choice == 4:
            modify_contacts()
        elif choice == 5:
            sys.exit()


mainmenu()

