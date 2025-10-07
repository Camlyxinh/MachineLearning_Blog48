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

#4.1. cap nhat ten sinh co code = sv09 thanh ten moi
cursor = conn.cursor()
sql="update student set name='Hoàng Lão tà' WHERE Code='sv09'"
cursor.execute(sql)

conn.commit()

print(cursor.rowcount, "record(s) affected")


# cap nhat ten sinh vien co code sv09 thanh ten moi nhu viet dang SQL Injection
cursor = conn.cursor()
sql="update student set name=%s WHERE code=%s"
val=('Hoàng Lão Tà', 'sv09')

cursor.execute(sql,val)

conn.commit()

print(cursor.rowcount, "record(s) affected")
