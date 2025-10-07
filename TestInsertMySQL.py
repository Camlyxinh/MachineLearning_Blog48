import mysql.connector

server="localhost"
port=3306
database="studentmanagement"
username="root"
password="@Obama123"

conn = mysql.connector.connect(
                host=server,
                port=port,
                database=database,
                user=username,
                password=password)

#3.1 them moi 1 student
cursor = conn.cursor()

sql = "insert into student(code, name,age) value (%s, %s, %s)"

val=("sv06", "Tran Nhu Cam Ly", 22)

cursor.execute(sql,val)

conn.commit()

print(cursor.rowcount, "record inserted")

cursor.close()

#3.2 them moi nhieu student:
cursor = conn.cursor()

sql="insert into student (code, name, age) values (%s, %s, %s)"

val=[
    ("sv07", "Trần Quyết Chiến", 19),
    ("sv08", "Hồ Thắng", 22),
    ("sv09", "Hoàng Hà", 25),
]

cursor.executemany(sql,val)

conn.commit()

print(cursor.rowcount, "record inserted")

cursor.close()

