from db import get_db_connector

connection = get_db_connector()

print("Database connected successfully!")

cursor = connection.cursor()
cursor.execute("SELECT DATABASE()")

print("Current database:", cursor.fetchone())

cursor.close()
connection.close()