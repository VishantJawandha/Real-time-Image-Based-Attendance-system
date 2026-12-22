import tkinter as tk
import cv2
from PIL import Image, ImageTk

def mark_attendance():
    _,frame = cap.read()
    

def update_video():
    ret, frame = cap.read()
    if ret:
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        img = Image.fromarray(frame)
        img = ImageTk.PhotoImage(image=img)
        label.config(image=img)
        label.image = img
    label.after(10, update_video)

root = tk.Tk()
root.title("OpenCV Live Stream")

cap = cv2.VideoCapture(0)  # Change the parameter if using a different camera (e.g., 1 for an external camera)

label = tk.Label(root)
button = tk.Button(root, text="Mark Attendance", command=mark_attendance)
button.place(relx=0.5, rely=0.9, anchor=tk.CENTER)
label.pack()

update_video()

root.mainloop()

cap.release()
cv2.destroyAllWindows()
