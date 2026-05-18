Noise Detector :- 

- Import Statements(line no: 1 - 15) :
- import sounddevice as sd: Imports the SoundDevice library to capture live audio input from the microphone.
- import numpy as np: Imports NumPy for numerical calculations, especially for computing the sound volume.
- import tkinter as tk: Imports Tkinter to create the graphical user interface (GUI).
- from tkinter import messagebox: Imports the messagebox module for pop-up dialogs (not used in this code).
- import time: Imports the time module to generate timestamps and create delays.
- import csv: Imports the CSV module to store noise data in a spreadsheet file.
- import threading: Imports threading so the sound monitoring can run in the background while the GUI remains responsive.
- import cv2: Imports OpenCV to access the webcam and save images.

- (line no: 18 - 22)
- THRESHOLD = 10: Sets the maximum allowed noise level. If the volume exceeds this value, an alert is triggered.  
- DURATION = 1: Defines the monitoring interval in seconds.
- CSV_LOG = 'noise_log.csv': Specifies the filename used to store noise records.

- Then we are initializing CSV File(line no: 27 - 31) :-
- with open(CSV_LOG, 'w', newline='') as file:
Opens the CSV file in write mode. If the file does not exist, it is created; if it exists, it is overwritten.
- writer = csv.writer(file) :
Creates a CSV writer object to write rows into the file.
- writer.writerow(['time','volume (dB)]) :
Writes the header row containing the column names.

- The we are setting the GUI Setup(line no: 34 - 44) :-
- root = tk.Tk() : Creates the main application window.
- root.title('classroom noise detector') : Sets the title displayed on the window.
- root.geometry('400x200') : Sets the size of the window to 400×200 pixels.
- root.configure(bg='white') : Sets the background color to white.

- Then we are setting the labels...(line no: 47 - 54)

- Status Label :
- status_label = tk.Label(...) : Creates a label to show the current monitoring status.
- status_label.pack(pady=20) : Displays the label with vertical padding.
  
- Volume Label :
-  volume_label = tk.Label(...) : Creates a label to display the live volume level.
- volume_label.pack(pady=10) : Displays the label on the window.
  
- Alert Label :
- alert_label = tk.Label(...) : Creates a label to display a warning message when noise is detected.
- alert_label.pack(pady=10) : Displays the label on the window.

- Then we are setting all the functions(line no: 58 - 143)... 

- get_volume(indata) :
- Calculates the magnitude of the audio data using NumPy.
- Multiplies the result by 10 and returns it as an integer.

- log_noise(volume) :
- Opens the CSV file in append mode.
- Writes the current time and detected volume as a new row.

- capture_face_image() :
- Opens the default webcam.
- Captures one frame and saves it as face_HHMMSS.jpg.
- Releases the webcam after saving the image.

- alert_user(volume) :
- Updates the GUI to show a red “Noise Detected” message.
- Displays the current noise level.
- Captures a webcam image.

- reset_gui() :
- Restores the GUI to its normal monitoring state.
- Clears the alert message.
- audio_callback(indata, frames, time_info, status)
- Automatically runs whenever microphone data is received.
- Calculates the volume and updates the GUI.
- If the volume exceeds the threshold:
- Logs the data to CSV.
- Shows the alert.
- Waits 1.5 seconds.
- Resets the GUI.

- start_monitoring() :
- Starts the microphone input stream using audio_callback.
- Keeps the stream running in an infinite loop.
  
- run_monitoring() : 
- Creates a background thread to run start_monitoring().
- Starts the thread so the GUI and monitoring run simultaneously.

- Then we are executing the program(line no: 144 and 145)...

- run_monitoring() : Starts the sound monitoring thread.
- root.mainloop() : Starts the Tkinter event loop and keeps the GUI window open.
