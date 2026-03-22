import mysql.connector
from datetime import datetime
from connection import connection

# myCursor = connection.cursor()
# myCursor.execute("Show Databases")
# for i in myCursor:
#     print(i)

# myCursor.execute("CREATE DATABASE myschooldb")
# myCursor.execute("CREATE TABLE Students(ID VARCHAR(10), StudentNumber VARCHAR(50),Name CHAR(20),Surname CHAR(20),Birthdate VARCHAR(50),Gender TEXT)")

class Student:
    connection = connection
    myCursor = connection.cursor()

    def __init__(self,id,studentNumber,name,surname,birthdate,gender):
        if id is None:
            self.id = 0
        else:
            self.id = id
        self.studentNumber = studentNumber
        self.name = name
        self.surname = surname
        self.birthdate = birthdate
        self.gender = gender

    def saveStudent(self):
        sql = "INSERT INTO Students(StudentNumber,Name,Surname,Birthdate,Gender) VALUES(%s,%s,%s,%s,%s)"
        value = (self.studentNumber,self.name,self.surname,self.birthdate,self.gender)
        Student.myCursor.execute(sql,value)

        try:
            Student.connection.commit()
            print(f'{Student.myCursor.rowcount} tane kayıt eklendi.')
            print(f'son eklenen kaydın id numarası: {Student.myCursor.lastrowid}')
        except mysql.connector.Error as err:
            print('hata:',err)
        finally:
            Student.connection.close()
            print('database bağlantısı kapandı.')

    @staticmethod        
    def saveStudents(students):
        sql = "INSERT INTO Students(StudentNumber,Name,Surname,Birthdate,Gender) VALUES(%s,%s,%s,%s,%s)"
        value = students
        Student.myCursor.executemany(sql,value)

        try:
            Student.connection.commit()
            print(f'{Student.myCursor.rowcount} tane kayıt eklendi.')
            print(f'son eklenen kaydın id numarası: {Student.myCursor.lastrowid}')
        except mysql.connector.Error as err:
            print('hata:',err)
        finally:
            Student.connection.close()
            print('database bağlantısı kapandı.')

    @staticmethod
    def StudentInfo():
        # sql = "Select * From Students LIMIT 5"
        # sql = "Select * From Students"
        # sql = "Select StudentNumber,Name,Surname From Students"
        # sql = "Select Name,Surname From Students Where Gender='K'"
        # sql = "Select * From Students Where YEAR(Birthdate)=2005"
        # sql = "Select * From Students Where Name='Ali' and YEAR(birthdate)=2005"
        # sql = "Select * From Students Where Name LIKE '%an%' or Surname LIKE '%an%'"
        # sql = "Select COUNT(*) From Students Where Gender = 'E'"
        sql = "Select name,surname From Students Where Gender = 'K' Order By name,surname"
        Student.myCursor.execute(sql)

        try:
            results = Student.myCursor.fetchall()
            # print(results)
            for result in results:
                # print(f'{{result[2]} {result[3]}')
                # print(f'{result[0]}-{result[1]} {result[2]}')
                # print(f'{result[0]} {result[1]}')
                # print(f'{result}')
                # print(f'{result}')
                # print(f'{result}')
                print(f'{result}')

        except mysql.connector.Error as err:
            print('hata',err)
        finally:
            Student.connection.close()

# ahmet = Student("202","Ahmet","Yılmaz",datetime(2005,5,17),"E")
# ahmet.saveStudent()

    @staticmethod
    def getStudentById(id):
        sql = "select * from students where id=%s"
        value = (id,)

        Student.myCursor.execute(sql,value)
    
        try:
            obj = Student.myCursor.fetchone()
            return Student(obj[0],obj[1],obj[2],obj[3],obj[4],obj[5])
        except mysql.connector.Error as err:
            print('Error',err)

    def updateStudent(self):
        sql = "update students set studentnumber=%s,name=%s,surname=%s,birthdate=%s,gender=%s where id=%s"
        values = (self.studentNumber,self.name,self.surname,self.birthdate,self.gender,self.id)
        Student.myCursor.execute(sql,values)

        try:
            Student.connection.commit()
            print(f'{Student.myCursor.rowcount} tane kayıt güncellendi')
        except mysql.connector.Error as err:
            print('Hata:',err)

    @staticmethod
    def updateStudents(liste):
        sql = "update students set studentnumber=%s,name=%s,surname=%s,birthdate=%s,gender=%s where id=%s"
        values = []
        order = [1,2,3,4,5,0]

        for item in liste:
            item = [item[i] for i in order]
            values.append(item)
        Student.myCursor.executemany(sql,values)

        try:
            Student.connection.commit()
            print(f'{Student.myCursor.rowcount} tane kayıt güncellendi')
        except mysql.connector.Error as err:
            print('Hata:',err)

    @staticmethod
    def getStudentsGender(gender):
        sql = "select * from students where gender=%s"
        value = (gender,)

        Student.myCursor.execute(sql,value)
    
        try:
            return Student.myCursor.fetchall()
            
        except mysql.connector.Error as err:
            print('Error',err)

# student = Student.getStudentById(8)

# student.name = 'Fatih'
# student.surname = 'Yılmaz'

# student.updateStudent()

students = Student.getStudentsGender('E')
for i in students:
    print(i)

liste = []
for std in students:
    std = list(std)
    std[2] = 'Mr ' + std[2]
    liste.append(std)

Student.updateStudents(liste)

ogrenciler = [
    ("301","Ahmet","Yılmaz",datetime(2005,5,17),"E"),
    ("302","Ali","Can",datetime(2005,6,17),"E"),
    ("303","Canan","Tan",datetime(2005,7,7),"K"),
    ("304","Ayşe","Taner",datetime(2005,9,23),"K"),
    ("305","Bahadır","Toksöz",datetime(2005,7,27),"E"),
    ("306","Ali","Cenk",datetime(2005,8,25),"E"),

]










