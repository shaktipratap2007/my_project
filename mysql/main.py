import mysql.connector
conn=mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    db="college")
cursor=conn.cursor()
'''cursor.execute("select* from users")'''
'''cursor.execute("select* from users where id=3")
data=cursor.fetchall()
for row in data:
    print(row)'''
'''cursor.execute("create database college")'''
'''cursor.execute("create table users(id int,name varchar(20),trade varchar(40),age int)")'''
'''sql="insert into users(id,name,trade,age)values(%s,%s,%s,%s)"
val=(1,"shakti","copa",20)
val=(2,"sneha","electrician",21)
val=(3,"neha","fitter",25)
cursor.execute(sql,val)
cursor.execute("select* from users where id=3")
conn.commit()'''
cursor.execute("select* from users where id=3")
data=cursor.fetchall()
for row in data:
    print(row)

