import sqlite3
conn = sqlite3.connect('nutrients.db')
cursor = conn.cursor()
cursor.execute('''CREATE TABLE IF NOT EXISTS foods (
    name TEXT UNIQUE NOT NULL,
    calories REAL NOT NULL,
    protein REAL NOT NULL,
    fat REAL NOT NULL
)''')
foods = [
    ('apple', 95,25,0.3),
    ('banana', 89, 1.1, 0.3),
    ('boiled egg',77, 6.3, 5.3),
    ('grilled chicken',165, 31, 3.6),
    ('paneer',265, 18.3, 20.8),
    ('oats', 68, 2.4, 1.4),
    ('almonds',579,21.2,49.9),
    ('walnuts',654, 15.2,65.2),
    ('spinach', 23, 2.9, 0.4),
    ('broccoli', 34, 2.8, 0.4),
    ('sweet potato', 86, 1.6, 0.1),
    ('tofu', 76, 8.1, 4.8),
    ('brown rice', 111, 2.6, 0.9),
    ('quinoa', 120, 4.1, 1.9),
    ('lentils', 116, 9.0, 0.4),
    ('chickpeas', 164, 8.9, 2.6),
    ('salmon', 208, 20.4, 13.4),
    ('tuna', 132, 28, 1.3),
    ('greek yogurt', 59, 10, 0.4),
    ('milk', 42, 3.4, 1),
    ('cheese', 402, 25, 33),
    ('carrot', 41, 0.9, 0.2),
    ('cucumber', 16, 0.7, 0.1),
    ('orange', 47, 0.9, 0.1),
    ('papaya', 43, 0.5, 0.3),
    ('mango', 60, 0.8, 0.4),
    ('pineapple', 50, 0.5, 0.1),
    ('watermelon', 30, 0.6, 0.2),
    ('strawberries', 33, 0.7, 0.3),
    ('blueberries', 57, 0.7, 0.3),
    ('dates', 282, 2.5, 0.4),
    ('cashews', 553, 18, 44),

]
for food in foods:
    try:
        cursor.execute('INSERT INTO Foods (name,calories,protein,fat) VALUES (?,?,?,?)',food)
    except sqlite3.IntegrityError:
        pass
conn.commit()
conn.close()    