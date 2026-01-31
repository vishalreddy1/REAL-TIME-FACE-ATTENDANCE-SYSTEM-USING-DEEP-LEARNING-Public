"""
Real-Time Face Attendance System
Main application file for face detection, recognition, and attendance marking
"""

import cv2
import numpy as np
import os
import pickle
from datetime import datetime
import pandas as pd
from utils.face_detector import FaceDetector
from utils.face_recognizer import FaceRecognizer
from utils.database_manager import DatabaseManager
import tkinter as tk
from tkinter import messagebox, simpledialog
from PIL import Image, ImageTk

class FaceAttendanceSystem:
    def __init__(self):
        self.face_detector = FaceDetector()
        self.face_recognizer = FaceRecognizer()
        self.db_manager = DatabaseManager()
        self.video_capture = None
        self.is_running = False
        
    def start_camera(self):
        """Initialize video capture"""
        self.video_capture = cv2.VideoCapture(0)
        if not self.video_capture.isOpened():
            messagebox.showerror("Error", "Could not open webcam")
            return False
        return True
    
    def stop_camera(self):
        """Release video capture"""
        if self.video_capture:
            self.video_capture.release()
            cv2.destroyAllWindows()
    
    def register_new_student(self, name, student_id):
        """Register a new student by capturing multiple images"""
        if not self.start_camera():
            return False
        
        images = []
        count = 0
        required_images = 5
        
        print(f"Capturing {required_images} images for {name}...")
        print("Please look at the camera and maintain different poses")
        
        while count < required_images:
            ret, frame = self.video_capture.read()
            if not ret:
                break
            
            # Detect face
            faces = self.face_detector.detect_faces(frame)
            
            # Draw rectangle around face
            display_frame = frame.copy()
            for (x, y, w, h) in faces:
                cv2.rectangle(display_frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
                cv2.putText(display_frame, f"Captured: {count}/{required_images}", 
                          (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
            
            cv2.imshow('Register Student - Press SPACE to capture', display_frame)
            
            key = cv2.waitKey(1) & 0xFF
            if key == ord(' ') and len(faces) > 0:
                # Capture the face
                x, y, w, h = faces[0]
                face_img = frame[y:y+h, x:x+w]
                images.append(face_img)
                count += 1
                print(f"Image {count} captured!")
            elif key == ord('q'):
                break
        
        self.stop_camera()
        
        if len(images) >= 3:  # Minimum 3 images required
            # Train the model with new images
            success = self.face_recognizer.train_student(student_id, name, images)
            if success:
                # Save to database
                self.db_manager.add_student(student_id, name)
                messagebox.showinfo("Success", f"Student {name} registered successfully!")
                return True
            else:
                messagebox.showerror("Error", "Failed to train model")
                return False
        else:
            messagebox.showwarning("Warning", "Not enough images captured. Registration cancelled.")
            return False
    
    def mark_attendance_live(self):
        """Real-time attendance marking using webcam"""
        if not self.start_camera():
            return
        
        print("Starting live attendance system...")
        print("Press 'q' to quit")
        
        recognized_today = set()
        
        while True:
            ret, frame = self.video_capture.read()
            if not ret:
                break
            
            # Detect faces
            faces = self.face_detector.detect_faces(frame)
            
            # Process each detected face
            for (x, y, w, h) in faces:
                face_img = frame[y:y+h, x:x+w]
                
                # Recognize face
                student_id, confidence = self.face_recognizer.recognize_face(face_img)
                
                if student_id and confidence > 0.6:  # Confidence threshold
                    # Get student name
                    name = self.db_manager.get_student_name(student_id)
                    
                    # Mark attendance if not already marked today
                    if student_id not in recognized_today:
                        self.db_manager.mark_attendance(student_id, name)
                        recognized_today.add(student_id)
                        print(f"Attendance marked for {name} (ID: {student_id})")
                    
                    # Draw rectangle and name
                    cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
                    cv2.putText(frame, f"{name} ({confidence:.2f})", 
                              (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
                else:
                    # Unknown face
                    cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 0, 255), 2)
                    cv2.putText(frame, "Unknown", 
                              (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)
            
            # Display frame
            cv2.imshow('Face Attendance System - Press Q to quit', frame)
            
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
        
        self.stop_camera()
        print(f"Total students recognized today: {len(recognized_today)}")

class AttendanceGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Face Attendance System")
        self.root.geometry("600x400")
        
        self.system = FaceAttendanceSystem()
        
        # Create GUI elements
        self.create_widgets()
    
    def create_widgets(self):
        # Title
        title = tk.Label(self.root, text="Face Attendance System", 
                        font=("Arial", 20, "bold"), pady=20)
        title.pack()
        
        # Buttons
        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=20)
        
        register_btn = tk.Button(btn_frame, text="Register New Student", 
                                command=self.register_student,
                                width=20, height=2, bg="#4CAF50", fg="white",
                                font=("Arial", 12))
        register_btn.pack(pady=10)
        
        attendance_btn = tk.Button(btn_frame, text="Start Attendance", 
                                  command=self.start_attendance,
                                  width=20, height=2, bg="#2196F3", fg="white",
                                  font=("Arial", 12))
        attendance_btn.pack(pady=10)
        
        view_btn = tk.Button(btn_frame, text="View Attendance", 
                           command=self.view_attendance,
                           width=20, height=2, bg="#FF9800", fg="white",
                           font=("Arial", 12))
        view_btn.pack(pady=10)
        
        exit_btn = tk.Button(btn_frame, text="Exit", 
                           command=self.root.quit,
                           width=20, height=2, bg="#f44336", fg="white",
                           font=("Arial", 12))
        exit_btn.pack(pady=10)
    
    def register_student(self):
        name = simpledialog.askstring("Input", "Enter student name:")
        if not name:
            return
        
        student_id = simpledialog.askstring("Input", "Enter student ID:")
        if not student_id:
            return
        
        self.system.register_new_student(name, student_id)
    
    def start_attendance(self):
        self.system.mark_attendance_live()
    
    def view_attendance(self):
        self.system.db_manager.display_attendance()

def main():
    # Create necessary directories
    os.makedirs('database', exist_ok=True)
    os.makedirs('models', exist_ok=True)
    os.makedirs('assets', exist_ok=True)
    
    # Start GUI
    root = tk.Tk()
    app = AttendanceGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
