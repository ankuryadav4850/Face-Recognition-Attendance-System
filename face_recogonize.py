from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
import os
import cv2
import numpy as np
from datetime import datetime
import csv

class Face_Recognition:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")

        Label(self.root, text="FACE RECOGNITION", font=("times new roman", 35, "bold"), bg="black", fg="green").place(x=0, y=0, width=1530, height=60)

        left_image_width = 600
        right_image_width = 1530 - left_image_width

        image_left = Image.open(r"C:\Users\ankur\OneDrive\Desktop\project\project images\face_reco.jpg")
        image_left = image_left.resize((left_image_width, 730), Image.Resampling.LANCZOS)
        self.photoimg_left = ImageTk.PhotoImage(image_left)
        Label(self.root, image=self.photoimg_left).place(x=0, y=60, width=left_image_width, height=730)

        image_right_bg = Image.open(r"C:\Users\ankur\OneDrive\Desktop\project\project images\reco.jpg")
        image_right_bg = image_right_bg.resize((right_image_width, 730), Image.Resampling.LANCZOS)
        self.photoimg_right_bg = ImageTk.PhotoImage(image_right_bg)

        self.right_frame = Label(self.root, image=self.photoimg_right_bg)
        self.right_frame.place(x=left_image_width, y=60, width=right_image_width, height=730)

        b1 = Button(self.root, text="Face Recognition", cursor="hand2", font=('times new roman', 18, "bold"), bg="darkgreen", fg="white", command=self.face_recog)
        b1.place(x=left_image_width + (right_image_width // 2) - 100, y=600, width=200, height=40)

    def mark_attendance(self, id, name, roll, department):
        file_path = "ankur.csv"
        if not os.path.exists(file_path):
            with open(file_path, "w", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(["ID", "Name", "Roll No", "Department", "Time", "Date", "Status"])

        with open(file_path, "r", newline="") as f:
            reader = csv.reader(f)
            existing_entries = list(reader)
            for row in existing_entries:
                if len(row) >= 6 and row[0] == id and row[5] == datetime.now().strftime("%d/%m/%Y"):
                    return  # Already marked today

        with open(file_path, "a", newline="") as f:
            writer = csv.writer(f)
            time_now = datetime.now().strftime("%H:%M:%S")
            date_now = datetime.now().strftime("%d/%m/%Y")
            writer.writerow([id, name, roll, department, time_now, date_now, "Present"])

    def draw_boundry(self, img, classifier, scaleFactor, minNeighbors, color, text, clf):
        gray_image = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        features = classifier.detectMultiScale(gray_image, scaleFactor, minNeighbors)
        coord = []

        for (x, y, w, h) in features:
            cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 3)
            id, predict = clf.predict(gray_image[y:y + h, x:x + w])
            confidence = int((100 * (1 - predict / 300)))

            conn = mysql.connector.connect(host="localhost", user="root", password="12345678", database="face_recognition")
            my_cursor = conn.cursor()

            my_cursor.execute(f"SELECT student_name FROM Student WHERE Student_id={id}")
            n_result = my_cursor.fetchone()
            n = "+".join(n_result) if n_result else ""

            my_cursor.execute(f"SELECT Roll FROM Student WHERE Student_id={id}")
            r_result = my_cursor.fetchone()
            r = "+".join(r_result) if r_result else ""

            my_cursor.execute(f"SELECT Department FROM Student WHERE Student_id={id}")
            d_result = my_cursor.fetchone()
            d = "+".join(d_result) if d_result else ""

            my_cursor.execute(f"SELECT Student_id FROM Student WHERE Student_id={id}")
            fetched_id_result = my_cursor.fetchone()
            fetched_id = str(fetched_id_result[0]) if fetched_id_result else ""

            conn.close()

            if confidence > 75:
                cv2.putText(img, f"ID:{fetched_id}", (x, y - 80), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 3)
                cv2.putText(img, f"Roll:{r}", (x, y - 55), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 3)
                cv2.putText(img, f"Name:{n}", (x, y - 30), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 3)
                cv2.putText(img, f"Department:{d}", (x, y - 5), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 3)
                self.mark_attendance(fetched_id, n, r, d)
            else:
                cv2.rectangle(img, (x, y), (x + w, y + h), (0, 0, 255), 3)
                cv2.putText(img, "Unknown Face", (x, y - 5), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 3)

            coord = [x, y, w, h]
        return coord

    def face_recog(self):
        try:
            faceCascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
            clf = cv2.face.LBPHFaceRecognizer_create()
            clf.read("classifier.xml")

            video_cap = cv2.VideoCapture(0)
            while True:
                ret, img = video_cap.read()
                if not ret:
                    break
                self.draw_boundry(img, faceCascade, 1.1, 10, (255, 255, 255), "Face", clf)
                cv2.imshow("Welcome to Face Recognition", img)
                if cv2.waitKey(1) == 13:
                    break
            video_cap.release()
            cv2.destroyAllWindows()
        except Exception as es:
            messagebox.showerror("Error", f"Error during face recognition:\n{str(es)}", parent=self.root)

if __name__ == "__main__":
    root = Tk()
    obj = Face_Recognition(root)
    root.mainloop()
