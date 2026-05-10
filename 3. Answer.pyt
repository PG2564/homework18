import sqlite3

conn = sqlite3.connect("school.db")
cursor = conn.cursor()

# DISTINCT
cursor.execute("SELECT DISTINCT age FROM students")
print(cursor.fetchall())

# ORDER BY
cursor.execute("SELECT * FROM students ORDER BY marks DESC")
print(cursor.fetchall())

# GROUP BY
cursor.execute("""
SELECT age, AVG(marks)
FROM students
GROUP BY age
""")

print(cursor.fetchall())

conn.close()