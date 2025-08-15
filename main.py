from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
import os
from student import Student
from train import Train
from face_recogonize import Face_Recognition


class Face_Recogonition_System:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")

        # Top images
        image1 = Image.open(r"C:\Users\ankur\OneDrive\Desktop\project\project images\face2.jpg")
        image1 = image1.resize((500, 150), Image.Resampling.LANCZOS)
        self.photoimg1 = ImageTk.PhotoImage(image1)
        f_lbl1 = Label(self.root, image=self.photoimg1)
        f_lbl1.place(x=0, y=0, width=500, height=130)

        image2 = Image.open(r"C:\Users\ankur\OneDrive\Desktop\project\project images\face1.jpg")
        image2 = image2.resize((500, 150), Image.Resampling.LANCZOS)
        self.photoimg2 = ImageTk.PhotoImage(image2)
        f_lbl2 = Label(self.root, image=self.photoimg2)
        f_lbl2.place(x=500, y=0, width=500, height=130)

        image3 = Image.open(r"C:\Users\ankur\OneDrive\Desktop\project\project images\ggi.jpg")
        image3 = image3.resize((530, 150), Image.Resampling.LANCZOS)
        self.photoimg3 = ImageTk.PhotoImage(image3)
        f_lbl3 = Label(self.root, image=self.photoimg3)
        f_lbl3.place(x=1000, y=0, width=530, height=130)

        # Background image
        image4 = Image.open(r"C:\Users\ankur\OneDrive\Desktop\project\project images\banner background.jpg")
        image4 = image4.resize((1530,800), Image.Resampling.LANCZOS)
        self.photoimg4 = ImageTk.PhotoImage(image4)
        self.bg_lbl = Label(self.root, image=self.photoimg4)
        self.bg_lbl.place(x=0, y=130, width=1530, height=710)

        # Title label
        title_lbl = Label(self.bg_lbl, text="FACE RECOGNITION ATTENDANCE SYSTEM SOFTWARE", 
                          font=("times new roman", 35, "bold"), bg="white", fg="red")
        title_lbl.place(x=0, y=0, width=1530, height=60)

        # Student Button
        image5 = Image.open(r"C:\Users\ankur\OneDrive\Desktop\project\project images\background.jpg")
        image5 = image5.resize((220, 220), Image.Resampling.LANCZOS)
        self.photoimg5 = ImageTk.PhotoImage(image5)

        b1 = Button(self.bg_lbl, image=self.photoimg5,command=self.student_details, cursor="hand2")
        b1.place(x=100, y=100, width=220, height=220)

        
        b1_1 = Button(self.bg_lbl, text="Student Details",command=self.student_details ,cursor="hand2",
                 font=("times new roman", 15, "bold"), bg="blue", fg="white")    
        b1_1.place(x=100, y=300, width=220, height=40)

        #face detector

        image6= Image.open(r"C:\Users\ankur\OneDrive\Desktop\project\project images\face detect.jpg")
        image6 = image6.resize((220, 220), Image.Resampling.LANCZOS)
        self.photoimg6 = ImageTk.PhotoImage(image6)

        b1 = Button(self.bg_lbl, image=self.photoimg6,cursor="hand2",command=self.Face_Recognition,)
        b1.place(x=500, y=100, width=220, height=220)


        b2 = Button(self.bg_lbl, text="Face Detector",cursor="hand2",command=self.Face_Recognition,
                 font=("times new roman", 15, "bold"), bg="blue", fg="white")    
        b2.place(x=500, y=300, width=220, height=40)
 
             # Attendence

        image7= Image.open(r"C:\Users\ankur\OneDrive\Desktop\project\project images\attandence.jpg")
        image7 = image7.resize((220, 220), Image.Resampling.LANCZOS)
        self.photoimg7 = ImageTk.PhotoImage(image7)

        b1 = Button(self.bg_lbl, image=self.photoimg7,cursor="hand2")
        b1.place(x=900, y=100, width=220, height=220)


        b2 = Button(self.bg_lbl, text="Attendence",cursor="hand2",
                 font=("times new roman", 15, "bold"), bg="blue", fg="white")    
        b2.place(x=900, y=300, width=220, height=40)

         # HELP DESK

        image8= Image.open(r"C:\Users\ankur\OneDrive\Desktop\project\project images\help.jpg")
        image8 = image8.resize((220, 220), Image.Resampling.LANCZOS)
        self.photoimg8 = ImageTk.PhotoImage(image8)

        b1 = Button(self.bg_lbl, image=self.photoimg8,cursor="hand2")
        b1.place(x=1270, y=100, width=220, height=220)


        b2 = Button(self.bg_lbl, text="Help Desk",cursor="hand2",
                 font=("times new roman", 15, "bold"), bg="blue", fg="white")    
        b2.place(x=1270, y=300, width=220, height=40)

       # TRAIN DATA

        image9= Image.open(r"C:\Users\ankur\OneDrive\Desktop\project\project images\train.jpg")
        image9 = image9.resize((220, 220), Image.Resampling.LANCZOS)
        self.photoimg9 = ImageTk.PhotoImage(image9)

        b1 = Button(self.bg_lbl, image=self.photoimg9,cursor="hand2",command=self.train_data,)
        b1.place(x=100, y=400, width=220, height=220)


        b2 = Button(self.bg_lbl, text="Train Data",cursor="hand2",command=self.train_data,
                 font=("times new roman", 15, "bold"), bg="blue", fg="white")    
        b2.place(x=100, y=600, width=220, height=40)

    # Photos
        image15= Image.open(r"C:\Users\ankur\OneDrive\Desktop\project\project images\photos.jpg")
        image15 = image15.resize((220, 220), Image.Resampling.LANCZOS)
        self.photoimg15 = ImageTk.PhotoImage(image15)

        b1 = Button(self.bg_lbl, image=self.photoimg15,cursor="hand2",command=self.open_img)
        b1.place(x=500, y=400, width=220, height=220)


        b2 = Button(self.bg_lbl, text="Photos",cursor="hand2",command=self.open_img,
                 font=("times new roman", 15, "bold"), bg="blue", fg="white")    
        b2.place(x=500, y=600, width=220, height=40)

        # Developer

        image10= Image.open(r"C:\Users\ankur\OneDrive\Desktop\project\project images\developer.jpg")
        image10 = image10.resize((220, 220), Image.Resampling.LANCZOS)
        self.photoimg10 = ImageTk.PhotoImage(image10)

        b1 = Button(self.bg_lbl, image=self.photoimg10,cursor="hand2")
        b1.place(x=900, y=400, width=220, height=220)


        b2 = Button(self.bg_lbl, text="Developer",cursor="hand2",
                 font=("times new roman", 15, "bold"), bg="blue", fg="white")    
        b2.place(x=900, y=600, width=220, height=40)

        # EXIT

        image11= Image.open(r"C:\Users\ankur\OneDrive\Desktop\project\project images\exit.jpg")
        image11= image11.resize((220, 220), Image.Resampling.LANCZOS)
        self.photoimg11 = ImageTk.PhotoImage(image11)

        b1 = Button(self.bg_lbl, image=self.photoimg11,cursor="hand2")
        b1.place(x=1270, y=400, width=220, height=220)


        b2 = Button(self.bg_lbl, text="EXIT",cursor="hand2",
                 font=("times new roman", 15, "bold"), bg="blue", fg="white")    
        b2.place(x=1270, y=600, width=220, height=40)


    def open_img(self):
     os.startfile("data")
     
             

 #======================== Function button ============================#

    def student_details(self):
          self.new_window=Toplevel(self.root)
          self.app=Student(self.new_window)



    def train_data(self):
          self.new_window=Toplevel(self.root)
          self.app=Train(self.new_window)



    def Face_Recognition(self):
          self.new_window=Toplevel(self.root)
          self.app=Face_Recognition(self.new_window)







if __name__ == "__main__":
    root = Tk()
    obj = Face_Recogonition_System(root)
    root.mainloop()
