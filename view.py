import sqlite3
conn = sqlite3.connect('nutrients.db')
cursor = conn.cursor()

cursor.execute("SELECT * FROM Foods")
rows = cursor.fetchall()
print("ID | Name             | Calories | Protein | Fats")
print("----------------------------------------------------")
for row in rows:
    print(f"{row[0]:<2} | {row[1]:<16} | {row[2]:<8} | {row[3]:<7} | {row[4]}")

conn.close()    