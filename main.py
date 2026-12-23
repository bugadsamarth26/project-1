student = {}

while True:
    print("\n----STUDENT MANAGER APP----")
    print("1. Add Student")
    print("2. view Students")
    print("3. Check Marks")
    print("4. Exit")

    choice = input("enter your choice:")

    #add students
    if choice == "1":
        name = input("enter student name:")
        marks = int(input("enter marks:"))
        student[name] = marks
        print(name,"Successfully Added!")
        #also write as 
        #print(f"{name} successfully added!")

    #view students
    elif choice == "2":
        if not student:
            print("student not found")
        else:
            for name ,marks in student.items():
                print(name,":",marks)

    #check marks
    elif choice == "3":
        name = input("enter the student name:")

        if name in student:

            marks = student[name]

            if marks >= 40:
                print("pass")
            else:
                print("fail")    

        else:
            print("student not found")      

    #exit
    elif choice == "4":
        print("existing...")
        break

    else:
        print("in-valid input")




    