student_names = []
student_marks = []

while True:
    print("\n===== Student Marks Management System =====")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Update Marks")
    print("5. Delete Student")
    print("6. Exit")
    print("=" * 40)

    choice = input("Enter your choice (1-7): ").strip()
   

# ================ ADD STUDENT ================
    if choice == "1":
        name = input("Enter Student name: ").strip()

        if name in student_names:
            print(f"Student '{name}' already exists.\n")
        else:
            try:
                marks = float(input("Enter Student marks: "))

                if marks < 0 or marks > 100:
                    print("Marks must be between 0 and 100.\n")
                else:
                    student_names.append(name)
                    student_marks.append(marks)

                    print(f"Student '{name}' added successfully.\n")

            except ValueError:
                print("Please enter valid marks.\n")


#================DELETION================
    elif choice == "2":
        name = input("Enter Student name to delete: ").strip()


        if name in student_names:
            index = student_names.index(name)
            student_names.pop(index)
            student_marks.pop(index)
            print(f"Record for '{name}' deleted successfully.\n")
        else:
            print(f"Student '{name}' not found.\n")


# ================ UPDATION ================
    elif choice == "3":
        name = input("Enter Student name to update: ").strip()

        if name in student_names:
            index = student_names.index(name)
            print(f"Current marks: {student_marks[index]}")
            new_marks = float(input("Enter new marks: "))
            student_marks[index] = new_marks
            print(f"Marks for '{name}' updated successfully./n")
        else:
            print(f"Student '{name}' not found.\n")

            
# ================ TRAVERSAL================
    elif choice == "4":
        if len(students_name) == 0:
            print("no record to display.\n")

        else:
            print("\n{:<5} {:<20} {:<10}".format("no.","name","marks"))
            print("_" *35)
            for i in range(len(student_name)):
                print("\n{:<5} {:<20} {:<30}".format(i+1,student_names[i],students_marks[i]))
            print()

  #================SEARCH===================
    elif choice == "5":
        name = input("Enter Student name to search: ").strip()

        if name in student_names:
            index = student_names.index(name)
            print(f"{name}-> marks :{student_marks[index]}\n")
            
        else:
            print(f"Student '{name}' not found.\n")
 # ================ STATISTICS ================
    elif choice == "6":
        if len(student_marks) == 0:
            print("No records available for statistics.\n")
        else:
            total = sum(student_marks)
            average = total / len(student_marks)
            highest = max(student_marks)
            lowest = min(student_marks)  

            topper_index = student_marks.index(highest)
            weakest_index = student_marks.index(lowest)

            print("\n=======lass Statistics=======")
            print(f"Total Students : {len(student_names)}")
            print(f"Average Marks  : {average:.2f}")
            print(f"Highest Marks   : {highest} (Student:{student_name[topper_index]})")
            print(f"Lowest Marks   : {highest} (Student:{student_name[weakest_index]})")

# ================ EXIT ================
    elif choice == "7":
      print("Exiting program. Thank you")

    else:

     print("Invalid choice. Please enter a number betwwen 1 and 7.\n")
    
    

            

                 
            