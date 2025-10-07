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

#xoa student co id =14
conn = mysql.connector.connect(
    host=server,
    port=port, 
    database=database,
    user=username,
    password=password) 
cursor = conn.cursor()
sql="DELETE from student where ID=8"
cursor.execute(sql)

conn.commit()

print(cursor.rowcount, "record(s) affected")

#5.2 xoa student voi sql injection
conn = mysql.connector.connect(
        host=server, 
        port=port,
        database=database,
        user=username, 
        password=password)
cursor = conn.cursor()
sql="DELETE FROM student WHERE ID =%s"
val =(10,)

cursor.execute(sql,val)

conn.commit()


print(cursor.rowcount, "record(s) affected")