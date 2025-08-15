from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
import cv2

class Student:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")

        # Variables
        self.var_dep = StringVar()
        self.var_course = StringVar()
        self.var_year = StringVar()
        self.var_semester = StringVar()
        self.var_std_id = StringVar()
        self.var_std_name = StringVar()
        self.var_div = StringVar()
        self.var_roll = StringVar()
        self.var_gender = StringVar()
        self.var_dob = StringVar()
        self.var_email = StringVar()
        self.var_phone = StringVar()
        self.var_teacher = StringVar()
        self.var_address = StringVar()
        self.var_radio = StringVar()
        

        # Top images
        image1 = Image.open(r"C:\Users\ankur\OneDrive\Desktop\project\project images\student.jpg")
        image1 = image1.resize((500, 130), Image.Resampling.LANCZOS)
        self.photoimg1 = ImageTk.PhotoImage(image1)
        Label(self.root, image=self.photoimg1).place(x=0, y=0, width=500, height=130)

        image2 = Image.open(r"C:\Users\ankur\OneDrive\Desktop\project\project images\student2.jpg")
        image2 = image2.resize((500, 130), Image.Resampling.LANCZOS)
        self.photoimg2 = ImageTk.PhotoImage(image2)
        Label(self.root, image=self.photoimg2).place(x=500, y=0, width=500, height=130)

        image3 = Image.open(r"C:\Users\ankur\OneDrive\Desktop\project\project images\student1.jpg")
        image3 = image3.resize((530, 130), Image.Resampling.LANCZOS)
        self.photoimg3 = ImageTk.PhotoImage(image3)
        Label(self.root, image=self.photoimg3).place(x=1000, y=0, width=530, height=130)

        # Background image
        image4 = Image.open(r"C:\Users\ankur\OneDrive\Desktop\project\project images\banner background.jpg")
        image4 = image4.resize((1530, 800), Image.Resampling.LANCZOS)
        self.photoimg4 = ImageTk.PhotoImage(image4)
        self.bg_lbl = Label(self.root, image=self.photoimg4)
        self.bg_lbl.place(x=0, y=130, width=1530, height=710)

        # Title
        Label(self.bg_lbl, text="Student Management System", font=("times new roman", 35, "bold"), bg="black", fg="white").place(x=0, y=0, width=1550, height=60)

        main_frame = Frame(self.bg_lbl, bd=2)
        main_frame.place(x=10, y=68, width=1505, height=600)

        # Left frame
        left_frame = LabelFrame(main_frame, bd=2, relief=RIDGE, text="Student Details", font=("times new roman", 12, "bold"))
        left_frame.place(x=10, y=10, width=750, height=580)

        image_left = Image.open(r"C:\Users\ankur\OneDrive\Desktop\project\project images\student2.jpg")
        image_left = image_left.resize((750, 100), Image.Resampling.LANCZOS)
        self.photoimg_left = ImageTk.PhotoImage(image_left)
        Label(left_frame, image=self.photoimg_left).place(x=0, y=0, width=750, height=130)

        # Current course frame
        current_course_frame = LabelFrame(left_frame, bd=2, relief=RIDGE, text="Current Course", font=("times new roman", 12, "bold"))
        current_course_frame.place(x=0, y=125, width=750, height=100)

        Label(current_course_frame, text="Department", font=("times new roman", 12, "bold")).grid(row=0, column=0, padx=10, pady=5, sticky=W)
        dep_combo = ttk.Combobox(current_course_frame, textvariable=self.var_dep, font=("times new roman", 12, "bold"), state="readonly", width=20)
        dep_combo["values"] = ("Select Department", "CSE", "IT", "ECE", "EEE", "ME", "CE")
        dep_combo.current(0)
        dep_combo.grid(row=0, column=1, padx=10, pady=5, sticky=W)

        Label(current_course_frame, text="Course", font=("times new roman", 12, "bold")).grid(row=0, column=2, padx=10, pady=5, sticky=W)
        course_combo = ttk.Combobox(current_course_frame, textvariable=self.var_course, font=("times new roman", 12, "bold"), state="readonly", width=20)
        course_combo["values"] = ("Select Course", "Btech", "Cloud Computing", "AI/ML", "BE")
        course_combo.current(0)
        course_combo.grid(row=0, column=3, padx=10, pady=5, sticky=W)

        Label(current_course_frame, text="Year", font=("times new roman", 12, "bold")).grid(row=1, column=0, padx=10, pady=5, sticky=W)
        year_combo = ttk.Combobox(current_course_frame, textvariable=self.var_year, font=("times new roman", 12, "bold"), state="readonly", width=20)
        year_combo["values"] = ("Select Year", "1st", "2nd", "3rd", "4th")
        year_combo.current(0)
        year_combo.grid(row=1, column=1, padx=10, pady=5, sticky=W)

        Label(current_course_frame, text="Semester", font=("times new roman", 12, "bold")).grid(row=1, column=2, padx=10, pady=5, sticky=W)
        sem_combo = ttk.Combobox(current_course_frame, textvariable=self.var_semester, font=("times new roman", 12, "bold"), state="readonly", width=20)
        sem_combo["values"] = ("Select Semester", "1st", "2nd", "3rd", "4th", "5th", "6th", "7th", "8th")
        sem_combo.current(0)
        sem_combo.grid(row=1, column=3, padx=10, pady=5, sticky=W)

        # Class Student Frame
        class_Student_frame = LabelFrame(left_frame, bd=2, relief=RIDGE, text="Class Student Information", font=("times new roman", 12, "bold"))
        class_Student_frame.place(x=0, y=230, width=750, height=310)

        # Student Info rows
        labels = [
            ("StudentId", self.var_std_id),
            ("Student Name", self.var_std_name),
            ("Class Division", self.var_div),
            ("Roll No", self.var_roll),
            ("Gender", self.var_gender),
            ("Date of Birth", self.var_dob),
            ("Phone Number", self.var_phone),
            ("Address", self.var_address),
            ("Teacher Name", self.var_teacher),
        ]

        for i, (label_text, var) in enumerate(labels[:5]):
            Label(class_Student_frame, text=label_text, font=("times new roman", 12, "bold")).grid(row=i//2, column=(i%2)*2, padx=10, pady=5, sticky=W)
            ttk.Entry(class_Student_frame, textvariable=var, width=20, font=("times new roman", 12, "bold")).grid(row=i//2, column=(i%2)*2+1, padx=10, pady=5, sticky=W)

         # Email
        Label(class_Student_frame, text="Email", font=("times new roman", 12, "bold")).grid(row=2, column=0, padx=10, pady=5, sticky=W)
        ttk.Entry(class_Student_frame, textvariable=self.var_email, width=21, font=("times new roman", 12, "bold")).grid(row=2, column=1, padx=10, pady=5, sticky=W)


# Phone
        Label(class_Student_frame, text="Phone Number", font=("times new roman", 12, "bold")).grid(row=2, column=2, padx=10, pady=5, sticky=W)
        ttk.Entry(class_Student_frame, textvariable=self.var_phone, width=20, font=("times new roman", 12, "bold")).grid(row=2, column=3, padx=10, pady=5, sticky=W)

# Address
        Label(class_Student_frame, text="Address", font=("times new roman", 12, "bold")).grid(row=3, column=0, padx=10, pady=5, sticky=W)
        ttk.Entry(class_Student_frame, textvariable=self.var_address, width=20, font=("times new roman", 12, "bold")).grid(row=3, column=1, padx=10, pady=5, sticky=W)
        self.txt_address = ttk.Entry(class_Student_frame, textvariable=self.var_address, width=20, font=("times new roman", 13, "bold"))
        self.txt_address.grid(row=6, column=1, padx=10, sticky=W)


# Gender
        Label(class_Student_frame, text="Gender", font=("times new roman", 12, "bold")).grid(row=3, column=2, padx=10, pady=5, sticky=W)
        gender_frame = Frame(class_Student_frame)
        gender_frame.grid(row=3, column=3, padx=10, pady=5, sticky=W)
        ttk.Radiobutton(gender_frame, text="Male", variable=self.var_gender, value="Male").pack(side=LEFT)
        ttk.Radiobutton(gender_frame, text="Female", variable=self.var_gender, value="Female").pack(side=LEFT)

# Teacher Name (combobox)
        Label(class_Student_frame, text="Teacher Name", font=("times new roman", 12, "bold")).grid(row=4, column=0, padx=10, pady=5, sticky=W)
        teacher_combo = ttk.Combobox(class_Student_frame, textvariable=self.var_teacher, font=("times new roman", 12, "bold"), state="readonly", width=18)
        teacher_combo["values"] = ("Select Teacher", "Dr. A. Sharma", "Prof. B. Singh", "Ms. C. Gupta", "Mr. D. Mehta")
        teacher_combo.current(0)
        teacher_combo.grid(row=4, column=1, padx=10, pady=5, sticky=W)


        # Date of Birth (DOB)
        Label(class_Student_frame, text="Date of Birth", font=("times new roman", 12, "bold")).grid(row=4, column=2, padx=10, pady=5, sticky=W)
        ttk.Entry(class_Student_frame, textvariable=self.var_dob, width=20, font=("times new roman", 12, "bold")).grid(row=4, column=3, padx=10, pady=5, sticky=W)



        # Radio buttons
        ttk.Radiobutton(class_Student_frame, text="Take Photo Sample", variable=self.var_radio, value="Yes").grid(row=5, column=0)
        ttk.Radiobutton(class_Student_frame, text="No Photo Sample", variable=self.var_radio, value="No").grid(row=5, column=1)

        # Buttons
        button_1frame = Frame(class_Student_frame, bd=2, relief=RAISED)
        button_1frame.place(x=0, y=200, width=700, height=36)

        Button(button_1frame, text="Save", command=self.add_data, width=20, font=("times new roman", 12, "bold"), bg="blue").grid(row=0, column=0)
        Button(button_1frame, text="Update", command=self.update_data, width=20, font=("times new roman", 12, "bold"), bg="blue").grid(row=0, column=1)
        Button(button_1frame, text="Delete",command=self.delete_data, width=20, font=("times new roman", 12, "bold"), bg="blue").grid(row=0, column=2)
        Button(button_1frame, text="Reset",command=self.reset_data, width=20, font=("times new roman", 12, "bold"), bg="blue").grid(row=0, column=3)


        

        button_2frame = Frame(class_Student_frame, bd=2, relief=RAISED)
        button_2frame.place(x=0, y=235, width=700, height=35)

        Button(button_2frame, text="Take Photo",command=self.generate_dataset, width=37, font=("times new roman", 12, "bold"), bg="blue").grid(row=0, column=0)
        Button(button_2frame, text="Update Photo", width=38, font=("times new roman", 12, "bold"), bg="blue").grid(row=0, column=1)

        # Right Frame
        RIGHT_frame = LabelFrame(main_frame, bd=2, relief=RIDGE, text="Student Details", font=("times new roman", 12, "bold"))
        RIGHT_frame.place(x=770, y=10, width=720, height=580)

        image_right = Image.open(r"C:\Users\ankur\OneDrive\Desktop\project\project images\stu.jpg")
        image_right = image_right.resize((750, 100), Image.Resampling.LANCZOS)
        self.photoimg_right = ImageTk.PhotoImage(image_right)
        Label(RIGHT_frame, image=self.photoimg_right).place(x=0, y=0, width=750, height=130)

        # Search Frame
        Search_frame = LabelFrame(RIGHT_frame, bd=2, relief=RIDGE, text="Search System", font=("times new roman", 12, "bold"))
        Search_frame.place(x=0, y=130, width=710, height=70)

        Label(Search_frame, text="Search By", font=("times new roman", 12, "bold"), bg="red", fg="white").grid(row=0, column=0, padx=10, pady=5, sticky=W)
        Search_combo = ttk.Combobox(Search_frame, font=("times new roman", 12, "bold"), state="readonly", width=20)
        Search_combo["values"] = ("Select", "Roll_no", "Phone_no")
        Search_combo.current(0)
        Search_combo.grid(row=0, column=1, padx=10, pady=5, sticky=W)

        Search_entry = ttk.Entry(Search_frame, width=20, font=("times new roman", 12, "bold"))
        Search_entry.grid(row=0, column=2, padx=10, pady=5, sticky=W)

        Button(Search_frame, text="Search", width=10, font=("times new roman", 12, "bold"), bg="blue").grid(row=0, column=3, padx=4)
        Button(Search_frame, text="Show All", width=10, font=("times new roman", 12, "bold"), bg="blue").grid(row=0, column=4, padx=4)

        # Table Frame
        table_frame = Frame(RIGHT_frame, bd=2, relief=RIDGE)
        table_frame.place(x=0, y=210, width=710, height=320)

        scroll_x = ttk.Scrollbar(table_frame, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(table_frame, orient=VERTICAL)
        self.student_table = ttk.Treeview(table_frame,
            columns=("dep", "course", "year", "sem", "id", "name", "div", "roll", "gender", "dob", "email", "phone", "address", "teacher", "photo"),
            xscrollcommand=scroll_x.set,
            yscrollcommand=scroll_y.set)

        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)
        scroll_x.config(command=self.student_table.xview)
        scroll_y.config(command=self.student_table.yview)
        self.student_table.pack(fill=BOTH, expand=1)

        for col in self.student_table["columns"]:
            self.student_table.heading(col, text=col.capitalize())
            self.student_table.column(col, width=100)

        self.student_table["show"] = "headings"
        self.student_table.bind("<ButtonRelease>",self.get_cursor)
        self.fetch_data()
#=================================Function decalaration================
    def add_data(self):
        if self.var_dep.get()=="Select Department" or self.var_std_name.get()=="" or self.var_std_id.get()=="":
            messagebox.showerror("error","all field are required",parent=self.root)
        else:
           try:
                conn=mysql.connector.connect(host="localhost",user="root",password="12345678",database="face_recognition")
                my_cursor=conn.cursor()
                my_cursor.execute("insert into student values (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",(
                                                                                            
                                                                                            self.var_dep.get(),
                                                                                            self.var_course.get(),
                                                                                            self.var_year.get(),
                                                                                            self.var_semester.get(),
                                                                                            self.var_std_id.get(),
                                                                                            self.var_std_name.get(),
                                                                                            self.var_div.get(),
                                                                                            self.var_roll.get(),
                                                                                            self.var_gender.get(),
                                                                                            self.var_dob.get(),
                                                                                            self.var_email.get(),
                                                                                            self.var_phone.get(),
                                                                                            self.var_address.get(),
                                                                                            self.var_teacher.get(),
                                                                                            self.var_radio.get()
                                                                                           
                                                                                            
                                                                                ))
                conn.commit()
                conn.close()
                messagebox.showinfo("sucess","student details has been added successfully",parent=self.root)
           except Exception as es:
               messagebox.showerror("error",f"Due To :{str(es)}",parent=self.root)

#======================== Fetch Data ===========================================
    def fetch_data(self):
        conn=mysql.connector.connect(host="localhost",user="root",password="12345678",database="face_recognition")
        my_cursor=conn.cursor()
        my_cursor.execute("select * from student")
        data=my_cursor.fetchall()

        if len(data) !=0:
            self.student_table.delete(*self.student_table.get_children())
            for i in data:
                self.student_table.insert("",END,values=i)
            conn.commit()
            conn.close()



#================================== Get Cursor=====================================

    def get_cursor(self, event=""):
         cursor_row = self.student_table.focus()
         content = self.student_table.item(cursor_row)
         data = content["values"]
 
         if data:
            self.var_dep.set(data[0])
            self.var_course.set(data[1])
            self.var_year.set(data[2])
            self.var_semester.set(data[3])
            self.var_std_id.set(data[4])
            self.var_std_name.set(data[5])
            self.var_div.set(data[6])
            self.var_roll.set(data[7])
            self.var_gender.set(data[8])
            self.var_dob.set(data[9])
            self.var_email.set(data[10])
            self.var_phone.set(data[11])
            self.var_address.set(data[12])
            self.var_teacher.set(data[13])
            self.var_radio.set(data[14])

           # UPDATE FUNCTION
    def update_data(self):
                  
            if self.var_dep.get()=="Select Department" or self.var_std_name.get()=="" or self.var_std_id.get()=="":
                    messagebox.showerror("error","all field are required",parent=self.root)
            else:
                   
                try:
                        Update=messagebox.askyesno("Update","Do you want to update this student data", parent=self.root)
                        if Update > 0:

                             conn=mysql.connector.connect(host="localhost",user="root",password="12345678",database="face_recognition")
                             my_cursor=conn.cursor()
                             my_cursor.execute("update student set Department =%s,Course=%s,Year=%s,Semester=%s,Student_Name = %s,Division=%s,Roll=%s,Gender=%s,Dob=%s,Email=%s,Phone=%s,Address=%s,Teacher=%s,PhotoSample=%s where Student_id=%s",(
                                 
                                                                                                            self.var_dep.get(),
                                                                                                            self.var_course.get(),
                                                                                                            self.var_year.get(),
                                                                                                            self.var_semester.get(),
                                                                                                            self.var_std_name.get(),
                                                                                                            self.var_div.get(),
                                                                                                            self.var_roll.get(),
                                                                                                            self.var_gender.get(),
                                                                                                            self.var_dob.get(),
                                                                                                            self.var_email.get(),
                                                                                                            self.var_phone.get(),
                                                                                                            self.var_address.get(),
                                                                                                            self.var_teacher.get(),
                                                                                                            self.var_radio.get(),
                                                                                                            self.var_std_id.get()
                                                                                                         ))
                        else:  
                            if  not Update: 
                                return
                        messagebox.showinfo("Sucess","Student updated successfully updated completely",parent=self.root)
                        conn.commit()
                        self.fetch_data()
                        conn.close()
                except Exception as es:
                        messagebox.showerror("Error",f"Due To:{str(es)}",parent=self.root)

     

    #======================= Delete Function=================================

    def delete_data(self):
     if self.var_std_id.get() == "":
        messagebox.showerror("Error", "Student ID must be required", parent=self.root)
     else:
        try:
            delete = messagebox.askyesno("Student Delete Page", "Do you want to delete this student data?", parent=self.root)
            if delete > 0:
                conn = mysql.connector.connect(host="localhost", user="root", password="12345678", database="face_recognition")
                my_cursor = conn.cursor()
                sql = "DELETE FROM student WHERE Student_id = %s"
                val = (self.var_std_id.get(),)
                my_cursor.execute(sql, val)
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Delete", "Successfully deleted student details", parent=self.root)
            else:
                return
        except Exception as es:
            messagebox.showerror("Error", f"Due To: {str(es)}", parent=self.root)

      #============================ Reset data==========================
    def reset_data(self):
     self.var_dep.set("Select Department")
     self.var_course.set("Select Course")
     self.var_year.set("Select Year")
     self.var_semester.set("Select Semester")
     self.var_std_name.set("")
     self.var_div.set("Select Division")
     self.var_roll.set("")
     self.var_gender.set("Select Gender")
     self.var_dob.set("")
     self.var_email.set("")
     self.var_phone.set("")
     self.var_teacher.set("")
     self.var_radio.set("")
     self.var_std_id.set("")
    
    # ✅ For Text widget (Address field)
     self.txt_address.delete(0, END)

      # ========================== Generate deta set take photo sample ====================#


    def generate_dataset(self):
       if self.var_dep.get() == "Select Department" or self.var_std_name.get() == "" or self.var_std_id.get() == "":
           messagebox.showerror("Error", "All fields are required", parent=self.root)
           return

       try:
           conn = mysql.connector.connect(host="localhost", user="root", password="12345678", database="face_recognition")
           my_cursor = conn.cursor()
           my_cursor.execute("select * from student")
           myresult = my_cursor.fetchall()
           # student_id ko current form se lena behtar hai, jaise update function mein karte hain
           # id = 0
           # for x in myresult:
           #  id += 1 # This ID is just a counter, not the actual student_id from the form
           
           # Use the student ID from the form for both database update and file naming
           current_student_id = self.var_std_id.get()

           # Validate current_student_id as it's critical for database updates and dataset naming
           if not current_student_id:
               messagebox.showerror("Error", "Student ID is missing for dataset generation.", parent=self.root)
               return

           # Update the database (adjusting the update query as discussed previously)
           my_cursor.execute("UPDATE student SET Department = %s, Course = %s, Year = %s, Semester = %s, Student_Name = %s, Division = %s, Roll = %s, Gender = %s, Dob = %s, Email = %s, Phone = %s, Address = %s, Teacher = %s, PhotoSample = %s WHERE Student_id = %s", (
               self.var_dep.get(),
               self.var_course.get(),
               self.var_year.get(),
               self.var_semester.get(),
               self.var_std_name.get(),
               self.var_div.get(),
               self.var_roll.get(),
               self.var_gender.get(),
               self.var_dob.get(),
               self.var_email.get(),
               self.var_phone.get(),
               self.var_address.get(),
               self.var_teacher.get(),
               "Yes", # Assuming photo sample is taken
               current_student_id # Use the actual student ID for the WHERE clause
           ))
           conn.commit()
           conn.close()
           self.fetch_data() # Refresh the table after update
           # self.reset_data() # No need to reset data immediately after starting capture

           # ====== Open Camera & Capture Face Images ======
           face_classifier = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")

           # Modified face_cropped function
           def face_cropped(img):
               gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
               faces = face_classifier.detectMultiScale(gray, 1.3, 5)
               if len(faces) > 0: # Check if any faces were detected
                   for (x, y, w, h) in faces: # Take the first detected face (assuming one person at a time)
                       return img[y:y + h, x:x + w]
               return None # Explicitly return None if no face is detected

           cap = cv2.VideoCapture(0)
           img_id = 0
           while True:
               ret, my_frame = cap.read()
               cropped_face = face_cropped(my_frame) # Store the result of face_cropped
               if cropped_face is not None: # Check if a face was actually cropped
                   img_id += 1
                   face = cv2.resize(cropped_face, (450, 450))
                   face = cv2.cvtColor(face, cv2.COLOR_BGR2GRAY)
                   file_name_path = f"Data/user.{current_student_id}.{img_id}.jpg" # Use current_student_id here
                   cv2.imwrite(file_name_path, face)
                   cv2.putText(face, str(img_id), (50, 50), cv2.FONT_HERSHEY_COMPLEX, 2, (0, 255, 0), 2)
                   cv2.imshow("Cropped Face", face)

               if cv2.waitKey(1) == 13 or img_id == 50:
                   break

           cap.release()
           cv2.destroyAllWindows()
           messagebox.showinfo("Result", "Generating data set completed !!!")
           self.reset_data() # Reset data after dataset generation is truly complete

       except Exception as es:
             messagebox.showerror("Error", f"Due To: {str(es)}", parent=self.root)
              
                            











if __name__ == "__main__":
    root = Tk()
    obj = Student(root)
    root.mainloop()
