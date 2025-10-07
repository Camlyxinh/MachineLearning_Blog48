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

#2.1. truy vấn toàn bộ sinh viên
cursor = conn.cursor()
sql="select * from student"
cursor.execute(sql)

dataset=cursor.fetchall()
align='{0:<3} {1:<6} {2:<15} {3:<10}'
print(align.format('ID', 'Code', 'Name', 'Age'))
for item in dataset:
    id=item[0]
    code=item[1]
    name=item[2]
    age=item[3]
    avatar=item[4]
    intro=item[5]
    print(align.format(id, code, name, age))

cursor.close()

#2.2. truy van sinh viên có độ tuổi từ 22-26
cursor = conn.cursor()
sql="SELECT * FROM student where Age >=22 and Age <=26"
cursor.execute(sql)

dataset=cursor.fetchall()
align='{0:<3} {1:<6} {2:<15} {3:<10}'
print(align.format('ID', 'Code', 'Name', 'Age'))
for item in dataset:
    id=item[0]
    code=item[1]
    name=item[2]
    age=item[3]
    avatar=item[4]
    intro=item[5]
    print(align.format(id,code,name,age))

cursor.close()


#2.3 truy van toan bo sinh vien va sap xep theo tuoi tang dan
cursor = conn.cursor()
sql="SELECT * FROM student ORDER BY Age ASC"
cursor.execute(sql)


dataset=cursor.fetchall()
align='{0:<3} {1:<6} {2:<15} {3:<10}'
print(align.format('ID', 'Code', 'Name', "Age"))
for item in dataset:
    id=item[0]
    code=item[1]
    name=item[2]
    age=item[3]
    avatar=item[4]
    intro=item[5]
    print(align.format(id,code, name, age))

cursor.close()

#2.4 truy van sinh vien co do tuoi tu 22 toi 26 va sap xep theo tuoi giam dan
cursor = conn.cursor()
sql = "SELECT * FROM student where Age >=2 and Age <=26 ORDER BY Age DESC"
cursor.execute(sql)

dataset = cursor.fetchall()
align='{0:<3} {1:<6} {2:<15} {3:<10}'
print(align.format('ID', 'Code', 'Name', 'Age'))
for item in dataset:
    id=item[0]
    code=item[1]
    name=item[2]
    age=item[3]
    avatar=item[4]
    intro=item[5]
    print(align.format(id,code,name, age))

cursor.close()

#2.5 truy van chi tiet thong tin sv khi biet id
cursor = conn.cursor()
sql="SELECT * FROM student WHERE id=1"

cursor.execute(sql)

dataset=cursor.fetchone()
if dataset!=None:
    id, code, name, age, avatar, intro=dataset
    print("Id=", id)
    print("code=", code)
    print("name=", name)
    print("age=", age)

cursor.close()


#2.6. truy van dang phan trang Student:
#vd: co 6 phan tu, truy van 2 lan, moi lan 3 phan tu

cursor = conn.cursor()
sql="SELECT * FROM student LIMIT 3 OFFSET 0"
cursor.execute(sql)

dataset=cursor.fetchall()
align='{0:<3} {1:<6} {2:<15} {3:<10}'
print(align.format('ID', 'Code', 'Name', 'Age'))
for item in dataset:
    id=item[0]
    code=item[1]
    name=item[2]
    age=item[3]
    avatar=item[4]
    intro=item[5]
    print(align.format(id, code, name, age))

cursor.close()

#truy van lan 2
cursor = conn.cursor()
sql="SELECT * FROM student LIMIT 3 OFFSET 3"
cursor.execute(sql)

dataset=cursor.fetchall()
align='{0:<3} {1:<6} {2:<15} {3:<10}'
print(align.format('ID', 'Code', 'Name', 'Age'))
for item in dataset:
    id=item[0]
    code=item[1]
    name=item[2]
    age=item[3]
    avatar=item[4]
    intro=item[5]
    print(align.format(id, code, name, age))

cursor.close()

#LIMIT là số phần tử mà ta muốn truy vấn 
#OFFSET là vị trí ta bắt đầu truy vấn 

#có n dòng sv, mỗi lần try vấn là 3, lệnh để paging toàn bộ n
print("PAGING!!!!")
cursor = conn.cursor()
sql="SELECT count(*) FROM student"
cursor.execute(sql)
dataset=cursor.fetchone()
rowcount=dataset[0]

limit=3
step=3
for offset in range(0,rowcount,step):
    sql=f"SELECT * FROM student LIMIT {limit} OFFSET {offset}" 
    cursor.execute(sql)

    dataset=cursor.fetchall()
    align='{0:<3} {1:<6} {2:<15} {3:<10}'
    print(align.format('ID', 'Code', 'Name', 'Age'))
    for item in dataset:
        id=item[0]
        code=item[1]
        name=item[2]
        age=item[3]
        avatar=item[4]
        intro=item[5]
        print(align.format(id, code, name, age))

cursor.close()
