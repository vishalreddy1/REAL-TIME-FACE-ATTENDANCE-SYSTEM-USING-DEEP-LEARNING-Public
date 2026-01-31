"""
Test script for Face Attendance System
Run this to verify system installation and functionality
"""

import sys
import os

def test_imports():
    """Test if all required packages are installed"""
    print("Testing package imports...")
    
    try:
        import cv2
        print(f"✓ OpenCV version: {cv2.__version__}")
    except ImportError as e:
        print(f"✗ OpenCV not found: {e}")
        return False
    
    try:
        import numpy as np
        print(f"✓ NumPy version: {np.__version__}")
    except ImportError as e:
        print(f"✗ NumPy not found: {e}")
        return False
    
    try:
        import pandas as pd
        print(f"✓ Pandas version: {pd.__version__}")
    except ImportError as e:
        print(f"✗ Pandas not found: {e}")
        return False
    
    try:
        import PIL
        print(f"✓ Pillow version: {PIL.__version__}")
    except ImportError as e:
        print(f"✗ Pillow not found: {e}")
        return False
    
    try:
        import sklearn
        print(f"✓ scikit-learn version: {sklearn.__version__}")
    except ImportError as e:
        print(f"✗ scikit-learn not found: {e}")
        return False
    
    try:
        import tkinter
        print(f"✓ Tkinter available")
    except ImportError as e:
        print(f"✗ Tkinter not found: {e}")
        return False
    
    return True

def test_opencv_face_module():
    """Test if OpenCV face module is available"""
    print("\nTesting OpenCV face module...")
    
    try:
        import cv2
        recognizer = cv2.face.LBPHFaceRecognizer_create()
        print("✓ OpenCV face module is available")
        return True
    except AttributeError:
        print("✗ OpenCV face module not found")
        print("  Install with: pip install opencv-contrib-python")
        return False

def test_camera():
    """Test if camera is accessible"""
    print("\nTesting camera access...")
    
    try:
        import cv2
        cap = cv2.VideoCapture(0)
        
        if not cap.isOpened():
            print("✗ Camera not accessible")
            print("  Troubleshooting:")
            print("  - Check if camera is connected")
            print("  - Check camera permissions")
            print("  - Try different camera index (1, 2, etc.)")
            return False
        
        ret, frame = cap.read()
        cap.release()
        
        if ret:
            print(f"✓ Camera is working (Resolution: {frame.shape[1]}x{frame.shape[0]})")
            return True
        else:
            print("✗ Camera opened but cannot capture frames")
            return False
            
    except Exception as e:
        print(f"✗ Camera test failed: {e}")
        return False

def test_haar_cascade():
    """Test if Haar Cascade files are available"""
    print("\nTesting Haar Cascade classifiers...")
    
    try:
        import cv2
        cascade_path = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
        
        if os.path.exists(cascade_path):
            cascade = cv2.CascadeClassifier(cascade_path)
            if not cascade.empty():
                print("✓ Haar Cascade classifier is available")
                return True
            else:
                print("✗ Haar Cascade classifier failed to load")
                return False
        else:
            print("✗ Haar Cascade file not found")
            return False
            
    except Exception as e:
        print(f"✗ Haar Cascade test failed: {e}")
        return False

def test_directories():
    """Test if required directories exist or can be created"""
    print("\nTesting directory structure...")
    
    required_dirs = ['database', 'models', 'assets']
    
    for dir_name in required_dirs:
        try:
            os.makedirs(dir_name, exist_ok=True)
            print(f"✓ Directory '{dir_name}' is available")
        except Exception as e:
            print(f"✗ Cannot create directory '{dir_name}': {e}")
            return False
    
    return True

def test_system_modules():
    """Test if system modules can be imported"""
    print("\nTesting system modules...")
    
    try:
        from utils.face_detector import FaceDetector
        print("✓ FaceDetector module imported successfully")
    except ImportError as e:
        print(f"✗ FaceDetector import failed: {e}")
        return False
    
    try:
        from utils.face_recognizer import FaceRecognizer
        print("✓ FaceRecognizer module imported successfully")
    except ImportError as e:
        print(f"✗ FaceRecognizer import failed: {e}")
        return False
    
    try:
        from utils.database_manager import DatabaseManager
        print("✓ DatabaseManager module imported successfully")
    except ImportError as e:
        print(f"✗ DatabaseManager import failed: {e}")
        return False
    
    return True

def test_face_detection():
    """Test face detection functionality"""
    print("\nTesting face detection...")
    
    try:
        from utils.face_detector import FaceDetector
        import numpy as np
        
        detector = FaceDetector()
        
        # Create a dummy image
        dummy_image = np.zeros((480, 640, 3), dtype=np.uint8)
        
        # Try to detect faces (should return empty list)
        faces = detector.detect_faces(dummy_image)
        
        print("✓ Face detection is functional")
        return True
        
    except Exception as e:
        print(f"✗ Face detection test failed: {e}")
        return False

def run_all_tests():
    """Run all tests"""
    print("="*60)
    print("Face Attendance System - System Test")
    print("="*60)
    
    tests = [
        ("Package Imports", test_imports),
        ("OpenCV Face Module", test_opencv_face_module),
        ("Camera Access", test_camera),
        ("Haar Cascade", test_haar_cascade),
        ("Directory Structure", test_directories),
        ("System Modules", test_system_modules),
        ("Face Detection", test_face_detection),
    ]
    
    results = []
    
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"\n✗ {test_name} crashed: {e}")
            results.append((test_name, False))
        print()
    
    # Summary
    print("="*60)
    print("TEST SUMMARY")
    print("="*60)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "PASS" if result else "FAIL"
        symbol = "✓" if result else "✗"
        print(f"{symbol} {test_name}: {status}")
    
    print(f"\nTotal: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n✓ All tests passed! System is ready to use.")
        print("  Run 'python main.py' to start the application.")
        return True
    else:
        print(f"\n✗ {total - passed} test(s) failed. Please fix the issues above.")
        print("\nCommon solutions:")
        print("1. Install missing packages: pip install -r requirements.txt")
        print("2. Install opencv-contrib: pip install opencv-contrib-python")
        print("3. Check camera connections and permissions")
        print("4. Ensure Python version is 3.8 or higher")
        return False

if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)
