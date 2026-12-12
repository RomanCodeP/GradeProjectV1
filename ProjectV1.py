import os
import time
import csv

def portal():
    students = {}
    print("---------------------------")
    print("Welcome to the portal")
    studentorteacher = input("Are you a student or a teacher? ").lower().strip()
    if studentorteacher == "student":
         student()
    elif studentorteacher == "teacher":
        loginorregister = input("would you like to register or login? ")
        if loginorregister == "register":
                register()
        elif loginorregister == "login":
            login()
    else:
         print("Please write 'student' or 'teacher'")
         time.sleep(1)
         portal()

def register():
        registrationnameinput = (input("Type the name that you would like to create: ")).strip()
        with open("Gradecalculator.csv", "a+") as file:
            user = file.read()
            if registrationnameinput in user:
               print("This user is already in use, try with another one")
            else:
                PasswordInputRegistration = (input("Type a password for your account: "))
                with open("Gradecalculator.csv", "a") as file:
                    file.write(registrationnameinput + "," + PasswordInputRegistration + "\n")

#                 print("User avalible")
def login():
     loginnameinput = input("Enter your username: ").strip()
     with open("Gradecalculator.csv", "r") as file:
          found = False
          for line in file:
               name = line.strip().split(",")
               if loginnameinput == name[0]:
                    print(f"{name[0]}")
                    found = True
                    inputpassword = input("Enter the password: ")
                    if inputpassword == name[1]:
                         global globalname
                         globalname = loginnameinput
                         print(globalname)
                         classesTeacher()
                    else:
                         print("The password is incorrect")
          if found == True:
               print("user found")
               
          else:
               print("this user doesnt exist")



def classesTeacher():
     while True:
          global globalname
          global classes
          filenameteacher = f"{globalname}classes.csv"
          print(filenameteacher, "   valid") 
          print("-------------------------")
          print("-")
          print("-")
          print("- 1. create new class")
          print("-")
          print("-")
          print("-------------------------")
          classesteacherdecision = int(input("Enter a number: "))
          if classesteacherdecision == 1:
               createclassteacher()


def student():
     global numberoftestgpa
     name = input("Enter your student name: ").lower()
     with open(f"globalclasses.csv", "r") as file: 
          file.seek(0)
          numberoftestgpa = 0
          lineread = file.read().strip().split("|")
          for line in lineread:
            inline = line.split("'")
            if name in inline:
                  print(f"[{inline[3]}] You got a score of:", inline[9], "in this test:", inline[7])
                  newgrade = int(inline[9])
                  gpa.append(newgrade)
                  numberoftestgpa = numberoftestgpa + 1
          if sum(gpa) == 0:
               print("Your gpa is 0")
          else:
               total = sum(gpa) / numberoftestgpa
               print("Your GPA is:", total)

def createclassteacher():
     nameofclass = input("Enter the name of the new class: ") #######
     filenameteacher = f"{globalname}classes.csv"
     print("debug")
     with open(filenameteacher, "a+") as file:
          writer = csv.writer(file)
          lineread = file.read().split(",")
          for line in lineread:
               if line == (f'"{nameofclass},"'):
                    print(line)
                    print("EXISTEDDDDDDDDD")   
               else:
                    studentcount = int(input("How many students? "))
                    examcount = int(input("How many exams? "))
                    for i in range(int(studentcount)):
                         newstudent = input("[Student] name of the new student: ").lower()
                         students.append({newstudent: {}})
                         print(students)
                         for i in range(examcount):
                              nameofexams = input("[Test] Name of the test: ")
                              scoreexam = int(input("[Score] Enter the score 1-100: "))
                              students[-1][newstudent][nameofexams] = scoreexam
                    filenameofclass = f"{globalname}{nameofclass}"
                    with open(f"globalclasses.csv", "a+")as file:
                         writer = csv.writer(file)
                         for student in students:
                              for name, exams in student.items():
                                   for exam, score, in exams.items():
                                        writer.writerow([f"{globalname, nameofclass, name, exam}'{score}'|"])
                    students.clear
                    print("-----  valid execution  -----")
                    time.sleep(1)

students = [
    {}

]

gpa = []
numberoftestgpa = 0
globalname = "Notfound"
classes = 0
portal()
