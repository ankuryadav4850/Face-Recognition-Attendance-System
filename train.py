from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
import os
import cv2
import numpy as np # numpy import kiya hua hai, theek hai

class Train:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")

        # TRAIN DATA SET title (already at y=0, height=60)
        Label(self.root, text="TRAIN DATA SET", font=("times new roman", 35, "bold"), bg="black", fg="white").place(x=0, y=0, width=1530, height=60)

        # Top image (should start right after the title)
        image_top = Image.open(r"C:\Users\ankur\OneDrive\Desktop\project\project images\T.jpg")
        image_top = image_top.resize((1530, 350), Image.Resampling.LANCZOS) # Adjusted height
        self.photoimg_top = ImageTk.PhotoImage(image_top)
        Label(self.root, image=self.photoimg_top).place(x=0, y=60, width=1530, height=350) # y=60 (after title)

        # TRAIN DATA button (should start right after the top image)
        button_y_position = 410
        b1 = Button(self.root, text="TRAIN DATA", command=self.train_classifier, cursor="hand2", font=('times new roman',15,"bold"), bg="blue", fg="white")
        b1.place(x=0, y=button_y_position, width=1530, height=40) # y=410, height=40

        # Bottom image (should start right after the TRAIN DATA button)
        image_bottom = Image.open(r"C:\Users\ankur\OneDrive\Desktop\project\project images\r.jpg")
        image_bottom = image_bottom.resize((1530, 340), Image.Resampling.LANCZOS) # Adjusted height
        self.photoimg_bottom = ImageTk.PhotoImage(image_bottom)
        Label(self.root, image=self.photoimg_bottom).place(x=0, y=button_y_position + 40, width=1530, height=340) # y=410+40=450

    def train_classifier(self):
        data_dir = "data"
        # Check if the data directory exists
        if not os.path.exists(data_dir):
            messagebox.showerror("Error", f"Data directory '{data_dir}' not found. Please ensure you have captured face samples.", parent=self.root)
            return

        # Get all image paths from the data directory
        # Filter out non-image files if necessary (e.g., .DS_Store on macOS)
        path = [os.path.join(data_dir, file) for file in os.listdir(data_dir) if file.endswith(('.jpg', '.jpeg', '.png'))]

        if not path:
            messagebox.showerror("Error", "No image files found in the 'data' directory. Please capture face samples first.", parent=self.root)
            return

        faces = []
        ids = []

        for image_path in path: # Renamed 'image' to 'image_path' for clarity
            try:
                img = Image.open(image_path).convert('L') # Convert to Gray Scale image ('L' mode for grayscale)
                imageNp = np.array(img, 'uint8') # Convert PIL image to NumPy array

                # Extract ID from the filename (e.g., user.1.1.jpg -> ID is 1)
                # os.path.split(image_path)[1] gives 'user.1.1.jpg'
                # .split('.')[1] gives '1' (the ID part)
                id = int(os.path.split(image_path)[1].split('.')[1])

                faces.append(imageNp) # Append the NumPy array of the face
                ids.append(id)
                
                # Optionally display image during training, but it can be slow for many images
                # cv2.imshow("Training", imageNp)
                # cv2.waitKey(1) # Wait for 1ms, not necessarily for key press to break loop

            except Exception as e:
                print(f"Error processing image {image_path}: {e}")
                messagebox.showwarning("Warning", f"Could not process image {os.path.basename(image_path)}. Skipping.", parent=self.root)
                continue # Continue to the next image if there's an error

        ids = np.array(ids) # Convert IDs list to a NumPy array

        # Check if there are enough faces and IDs to train
        if len(faces) == 0 or len(ids) == 0:
            messagebox.showerror("Error", "No valid face samples found for training. Please ensure images are correctly formatted.", parent=self.root)
            return

        # =============================== trained the classifier and save ===============
        try:
            # LBPHFaceRecognizer requires opencv-contrib-python
            # Make sure you have it installed: pip install opencv-contrib-python
            clf = cv2.face.LBPHFaceRecognizer_create()
            clf.train(faces, ids)
            clf.write("classifier.xml") # Save the trained classifier
            cv2.destroyAllWindows() # Close any OpenCV windows that might be open
            messagebox.showinfo("Result", "Training data set complete and classifier saved!", parent=self.root)
        except cv2.error as e:
            messagebox.showerror("OpenCV Error", f"Error during training: {e}\nMake sure 'opencv-contrib-python' is installed.", parent=self.root)
        except Exception as e:
            messagebox.showerror("Error", f"An unexpected error occurred during training: {e}", parent=self.root)


if __name__ == "__main__":
    root = Tk()
    obj = Train(root)
    root.mainloop()