"""
Demo Script for Face Attendance System
Quick demonstration without GUI
"""

import cv2
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.face_detector import FaceDetector
from utils.face_recognizer import FaceRecognizer
from utils.database_manager import DatabaseManager

def demo_face_detection():
    """Demo: Face Detection"""
    print("\n" + "="*60)
    print("DEMO 1: Face Detection")
    print("="*60)
    print("This will open your camera and detect faces.")
    print("Press 'Q' to quit\n")
    
    detector = FaceDetector()
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("Error: Could not open camera")
        return False
    
    print("Camera opened successfully!")
    print("Detection running... Press 'Q' to quit")
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        # Detect faces
        faces = detector.detect_faces(frame)
        
        # Draw rectangles
        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
            cv2.putText(frame, "Face Detected", (x, y-10),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
        
        # Display count
        cv2.putText(frame, f"Faces: {len(faces)}", (10, 30),
                   cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        
        cv2.imshow('Face Detection Demo - Press Q to quit', frame)
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    cap.release()
    cv2.destroyAllWindows()
    print("✓ Demo completed!\n")
    return True

def demo_registration():
    """Demo: Student Registration"""
    print("\n" + "="*60)
    print("DEMO 2: Student Registration")
    print("="*60)
    print("This will register a demo student.")
    print("Look at the camera and press SPACE to capture (5 times)\n")
    
    detector = FaceDetector()
    recognizer = FaceRecognizer()
    db_manager = DatabaseManager()
    
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("Error: Could not open camera")
        return False
    
    student_name = "Demo Student"
    student_id = "DEMO001"
    
    images = []
    count = 0
    required = 5
    
    print(f"Registering: {student_name} (ID: {student_id})")
    print(f"Capture {required} images by pressing SPACE")
    
    while count < required:
        ret, frame = cap.read()
        if not ret:
            break
        
        faces = detector.detect_faces(frame)
        
        display_frame = frame.copy()
        for (x, y, w, h) in faces:
            cv2.rectangle(display_frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
        
        cv2.putText(display_frame, f"Captured: {count}/{required}", (10, 30),
                   cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        cv2.putText(display_frame, "Press SPACE to capture", (10, 60),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        
        cv2.imshow('Registration Demo - Press SPACE to capture, Q to quit', display_frame)
        
        key = cv2.waitKey(1) & 0xFF
        if key == ord(' ') and len(faces) > 0:
            x, y, w, h = faces[0]
            face_img = frame[y:y+h, x:x+w]
            images.append(face_img)
            count += 1
            print(f"  Image {count} captured!")
        elif key == ord('q'):
            break
    
    cap.release()
    cv2.destroyAllWindows()
    
    if len(images) >= 3:
        print("\nTraining model...")
        success = recognizer.train_student(student_id, student_name, images)
        if success:
            db_manager.add_student(student_id, student_name)
            print(f"✓ {student_name} registered successfully!\n")
            return True
        else:
            print("✗ Training failed\n")
            return False
    else:
        print("✗ Not enough images captured\n")
        return False

def demo_recognition():
    """Demo: Face Recognition"""
    print("\n" + "="*60)
    print("DEMO 3: Face Recognition & Attendance")
    print("="*60)
    print("This will recognize registered faces and mark attendance.")
    print("Press 'Q' to quit\n")
    
    detector = FaceDetector()
    recognizer = FaceRecognizer()
    db_manager = DatabaseManager()
    
    # Check if any students are registered
    students = recognizer.get_all_students()
    if not students:
        print("No students registered. Please run Demo 2 first.")
        return False
    
    print(f"Registered students: {len(students)}")
    print("Recognition running... Press 'Q' to quit")
    
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("Error: Could not open camera")
        return False
    
    recognized_today = set()
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        faces = detector.detect_faces(frame)
        
        for (x, y, w, h) in faces:
            face_img = frame[y:y+h, x:x+w]
            student_id, confidence = recognizer.recognize_face(face_img)
            
            if student_id and confidence > 0.5:
                name = db_manager.get_student_name(student_id)
                
                # Mark attendance
                if student_id not in recognized_today:
                    db_manager.mark_attendance(student_id, name)
                    recognized_today.add(student_id)
                    print(f"✓ Attendance marked for {name}")
                
                # Draw green rectangle for recognized
                cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
                cv2.putText(frame, f"{name} ({confidence:.2f})", (x, y-10),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
            else:
                # Draw red rectangle for unknown
                cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 0, 255), 2)
                cv2.putText(frame, "Unknown", (x, y-10),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)
        
        cv2.putText(frame, f"Recognized Today: {len(recognized_today)}", (10, 30),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        
        cv2.imshow('Recognition Demo - Press Q to quit', frame)
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    cap.release()
    cv2.destroyAllWindows()
    
    print(f"\n✓ Demo completed! Total recognized: {len(recognized_today)}\n")
    return True

def demo_attendance_report():
    """Demo: View Attendance Report"""
    print("\n" + "="*60)
    print("DEMO 4: Attendance Report")
    print("="*60)
    
    db_manager = DatabaseManager()
    
    # Display today's attendance
    print("\nToday's Attendance:")
    db_manager.display_attendance()
    
    # Show statistics
    stats = db_manager.get_attendance_statistics()
    print("\n" + "-"*60)
    print("Statistics:")
    print(f"  Total Records: {stats.get('total_records', 0)}")
    print(f"  Unique Students: {stats.get('unique_students', 0)}")
    if stats.get('date_range'):
        print(f"  Date Range: {stats['date_range'].get('start', 'N/A')} to {stats['date_range'].get('end', 'N/A')}")
    
    print("\n✓ Report displayed!\n")
    return True

def main():
    """Main demo menu"""
    print("\n" + "="*60)
    print("FACE ATTENDANCE SYSTEM - DEMO")
    print("="*60)
    print("\nThis demo will walk you through the system features.\n")
    
    demos = [
        ("Face Detection", demo_face_detection),
        ("Student Registration", demo_registration),
        ("Face Recognition & Attendance", demo_recognition),
        ("Attendance Report", demo_attendance_report),
    ]
    
    while True:
        print("\nAvailable Demos:")
        for i, (name, _) in enumerate(demos, 1):
            print(f"  {i}. {name}")
        print(f"  {len(demos) + 1}. Run All Demos")
        print(f"  0. Exit")
        
        try:
            choice = int(input("\nEnter your choice: "))
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue
        
        if choice == 0:
            print("\nThank you for trying the demo!")
            break
        elif 1 <= choice <= len(demos):
            name, demo_func = demos[choice - 1]
            demo_func()
        elif choice == len(demos) + 1:
            print("\nRunning all demos...")
            for name, demo_func in demos:
                print(f"\n→ Starting: {name}")
                input("Press ENTER to continue...")
                demo_func()
            print("\n✓ All demos completed!")
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nDemo interrupted by user. Goodbye!")
    except Exception as e:
        print(f"\nError: {e}")
        import traceback
        traceback.print_exc()
