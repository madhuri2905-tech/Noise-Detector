#importing sound device for tracking the sound
import sounddevice as sd
#importing numerical python for getting the value of dB
import numpy as np
#importing tkinter for GUI
import tkinter as tk
from tkinter import messagebox
#importing time to track the time
import time
#comma separated value file
import csv
#importing threading to run the code simuntaineously
import threading
#importing cv2 for accesing the camera
import cv2

#the max limit is 10, beyond that - the alert will pop-up
THRESHOLD = 10
#the time duration
DURATION = 1
#naming the folder
CSV_LOG = 'noise_log.csv'

#checking if the file exists or not.
#if yes it will write in the file.
#if not it will create a file and write.
with open(CSV_LOG, 'w', newline= '') as file:
    #the function writer accesses to write
    writer = csv.writer(file)
    #the heading of the file
    writer.writerow(['time', 'volume (dB)'])

#creating the screen
root = tk.Tk()
#title of the window
root.title('classroom noise detector')
#size of the screen
root.geometry('400x200')
#background color of the screen
root.configure(bg='white')
#creating a label - manitoring (to monitor the sound or volume)
status_label = tk.Label(root,text='status:monitoring',font=('Arial',14),bg='white')
#putting or printing the label on the screen
status_label.pack(pady=20)

#creating another label - volume (to display the volume on the screen)
volume_label = tk.Label(root, text='volume: 0 dB',font=('Arial',12),bg='white')
#printing it on the screen
volume_label.pack(pady=10)

#creating another label - alert (to display when the volume crossed the max)
alert_label = tk.Label(root, text='',bg='white', font=('Arial',16,'bold'),fg='red')
#putting it on the screen
alert_label.pack(pady=10)

#defining a function - get_volume(indata - the arguement(input data))
#we are defining this function to get the volume
def get_volume(indata):
    #using fuction linalg(linear algebra) to conver the data in mathematical format
    volume_norm = np.linalg.norm(indata)*10
    #returning the value in integer form
    return int(volume_norm)

#defining a function - log_noise
#to write the noise and the data in the csv file
def log_noise(volume):
    #in the csv file we are appending the new data
    with open(CSV_LOG,'a', newline = '') as file:
        #we are writing it in the csv file
        writer = csv.writer(file)
        #we are writing in the format - hour:minutes:seconds
        writer.writerow([time.strftime('%H:%M:%S'), volume])

#defining the function - capture_face_image
#to capture the img when loud volume is detected
def capture_face_image():
    #capturing the vedio on the webcam(default camera in the system)
    cap = cv2.VideoCapture(0)
    #checking if the frame is captured or not
    ret, frame = cap.read()
    if ret:
        #adding the time as the title
        timestamp = time.strftime('%H%M%S')
        #naming the file as - face_timestamp(the variable).jpg
        filename = f'face_{timestamp}.jpg'
        cv2.imwrite(filename, frame)
    #releasing the frame
    cap.release()

#defining a variable - alert_user
#to send as alert message when the volume has extended then the max
def alert_user(volume):
    #the below alert is printed when the dB is more than 10
    status_label.config(text='status: noise detected',fg='red')
    alert_label.config(text=f'noise level:{volume} dB')
    #updating the changes
    root.update()
    #the image is captured
    capture_face_image()

#defining the variable - reset_gui
#to reset the screen
def reset_gui():
    #the following label is printed
    status_label.config(text='status:monitoring...',fg='black')
    alert_label.config(text='')
    #updating the changes 
    root.update()

#defining the function - audio_callback
#to check it the volume is more than max
def audio_callback(indata,frames,time_info,status):
    #saving the get_volume function in the variable volume
    volume = get_volume(indata)
    #the following is printed once the computer detects the sound
    volume_label.config(text=f'volume:{volume} dB')
    #checking if the volume is greater than the max limit
    if volume > THRESHOLD:
        #recalling the functions
        log_noise(volume)
        alert_user(volume)
        #the system will take a pause(delay) of 1.5 time limit
        time.sleep(1.5)
        #recalling the function reset_gui
        reset_gui()

#defining a function - start_monitoring
def start_monitoring():
    #InputStream - 
    with sd.InputStream(callback=audio_callback):
        #starting an infinite loop
        while True:
            #setting the pause as the time limit in the duration
            time.sleep(DURATION)

#defining the function run_monitoring
def run_monitoring():
    #running all the libraries simuntaineously using threading
    monitor_thread = threading.Thread(target=start_monitoring)
    # 
    monitor_thread.daemon=True
    #
    monitor_thread.start()
run_monitoring()
root.mainloop()