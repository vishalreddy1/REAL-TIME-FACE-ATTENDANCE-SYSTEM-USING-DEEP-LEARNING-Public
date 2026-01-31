# SETUP INSTRUCTIONS

## Quick Setup Guide for Face Attendance System

### 1. System Requirements

**Hardware:**
- Computer with webcam (built-in or external)
- Minimum 4GB RAM
- 2GB free disk space

**Software:**
- Python 3.8 or higher
- pip (Python package manager)
- Git (for cloning repository)

### 2. Installation Steps

#### Windows

1. **Install Python**
   - Download Python from https://www.python.org/downloads/
   - During installation, check "Add Python to PATH"
   - Verify installation:
     ```cmd
     python --version
     ```

2. **Clone Repository**
   ```cmd
   git clone https://github.com/yourusername/face-attendance-system.git
   cd face-attendance-system
   ```

3. **Create Virtual Environment**
   ```cmd
   python -m venv venv
   venv\Scripts\activate
   ```

4. **Install Dependencies**
   ```cmd
   pip install -r requirements.txt
   ```

5. **Run Application**
   ```cmd
   python main.py
   ```

#### macOS

1. **Install Python**
   ```bash
   # Install Homebrew if not already installed
   /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
   
   # Install Python
   brew install python
   python3 --version
   ```

2. **Clone Repository**
   ```bash
   git clone https://github.com/yourusername/face-attendance-system.git
   cd face-attendance-system
   ```

3. **Create Virtual Environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

4. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Run Application**
   ```bash
   python main.py
   ```

#### Linux (Ubuntu/Debian)

1. **Install Python and Dependencies**
   ```bash
   sudo apt update
   sudo apt install python3 python3-pip python3-venv git
   sudo apt install python3-tk  # For Tkinter GUI
   ```

2. **Clone Repository**
   ```bash
   git clone https://github.com/yourusername/face-attendance-system.git
   cd face-attendance-system
   ```

3. **Create Virtual Environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

4. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Run Application**
   ```bash
   python main.py
   ```

### 3. First Time Setup

1. **Launch the Application**
   - Run `python main.py`
   - The GUI window will appear

2. **Register First Student**
   - Click "Register New Student"
   - Enter student name (e.g., "John Doe")
   - Enter student ID (e.g., "STU001")
   - Look at camera and press SPACE 5 times to capture images
   - Wait for training to complete

3. **Test Recognition**
   - Click "Start Attendance"
   - Camera will activate
   - System will recognize registered face
   - Press 'Q' to stop

4. **View Attendance**
   - Click "View Attendance"
   - Check `database/attendance.csv` for records

### 4. Troubleshooting

#### Camera Not Working

**Issue:** Camera doesn't open or shows black screen

**Solutions:**
- Check camera permissions in system settings
- Close other applications using the camera
- Try different camera index:
  ```python
  # In main.py, change:
  self.video_capture = cv2.VideoCapture(0)
  # to:
  self.video_capture = cv2.VideoCapture(1)  # or 2, 3, etc.
  ```

#### Import Errors

**Issue:** `ModuleNotFoundError` or `ImportError`

**Solutions:**
- Ensure virtual environment is activated
- Reinstall dependencies:
  ```bash
  pip install --upgrade -r requirements.txt
  ```
- Install opencv-contrib separately:
  ```bash
  pip install opencv-contrib-python
  ```

#### Low Recognition Accuracy

**Issue:** System doesn't recognize faces accurately

**Solutions:**
- Capture more training images (recommended: 5-10 images)
- Ensure good lighting conditions
- Keep face frontal and upright
- Adjust confidence threshold in `face_recognizer.py`:
  ```python
  if confidence_score > 0.5:  # Lower this value (e.g., 0.4) for more lenient recognition
  ```

#### GUI Not Appearing

**Issue:** No GUI window appears

**Solutions:**
- On Linux, install Tkinter:
  ```bash
  sudo apt-get install python3-tk
  ```
- On macOS, reinstall Python with Tkinter support
- Verify Tkinter installation:
  ```python
  python -c "import tkinter; print('Tkinter OK')"
  ```

### 5. Testing the System

#### Quick Test Script

Create `test_camera.py`:
```python
import cv2

# Test camera
cap = cv2.VideoCapture(0)
if cap.isOpened():
    print("Camera is working!")
    ret, frame = cap.read()
    if ret:
        cv2.imshow('Test', frame)
        cv2.waitKey(2000)
    cap.release()
    cv2.destroyAllWindows()
else:
    print("Camera not available")
```

Run: `python test_camera.py`

### 6. Advanced Configuration

#### Adjusting Detection Sensitivity

Edit `utils/face_detector.py`:
```python
faces = self.face_cascade.detectMultiScale(
    gray,
    scaleFactor=1.1,      # Smaller = more sensitive (try 1.05)
    minNeighbors=5,       # Lower = more detections (try 3)
    minSize=(30, 30),     # Smaller = detect smaller faces
    flags=cv2.CASCADE_SCALE_IMAGE
)
```

#### Changing Recognition Parameters

Edit `utils/face_recognizer.py`:
```python
self.lbph_recognizer = cv2.face.LBPHFaceRecognizer_create(
    radius=2,           # Try 1 or 3
    neighbors=8,        # Try 16
    grid_x=8,          # Try 4 or 16
    grid_y=8           # Try 4 or 16
)
```

### 7. Data Management

#### Backup Data
```bash
# Create backup directory
mkdir backup

# Backup database
cp -r database/ backup/database_$(date +%Y%m%d)/

# Backup models
cp -r models/ backup/models_$(date +%Y%m%d)/
```

#### Reset System
```bash
# Remove all data (WARNING: This deletes everything!)
rm -rf database/*.json database/*.csv models/*.pkl models/*.yml
```

### 8. Performance Optimization

**For better performance:**

1. Use good quality camera (720p or higher)
2. Ensure proper lighting (natural or bright artificial)
3. Train with 5-10 images per student
4. Capture training images in similar conditions to usage
5. Clean camera lens regularly
6. Close unnecessary applications

**Recommended lighting:**
- Brightness: 300-500 lux
- Avoid direct sunlight on face
- Avoid strong shadows
- Use diffused lighting if possible

### 9. Deployment

#### Running as Background Service (Linux)

Create systemd service file:
```bash
sudo nano /etc/systemd/system/face-attendance.service
```

Add:
```ini
[Unit]
Description=Face Attendance System
After=network.target

[Service]
Type=simple
User=yourusername
WorkingDirectory=/path/to/face-attendance-system
ExecStart=/path/to/venv/bin/python main.py
Restart=always

[Install]
WantedBy=multi-user.target
```

Enable and start:
```bash
sudo systemctl enable face-attendance.service
sudo systemctl start face-attendance.service
```

### 10. Support

For issues or questions:
- Check GitHub Issues: https://github.com/yourusername/face-attendance-system/issues
- Read documentation: README.md
- Contact: your.email@example.com

### 11. Updates

Keep system updated:
```bash
# Pull latest changes
git pull origin main

# Update dependencies
pip install --upgrade -r requirements.txt
```

### 12. Security Best Practices

1. **Protect Database Files**
   - Set appropriate file permissions
   - Consider encrypting student data
   - Regular backups

2. **Camera Access**
   - Only grant camera access when needed
   - Close application when not in use

3. **Data Privacy**
   - Inform students about data collection
   - Implement data retention policies
   - Comply with local privacy laws (GDPR, etc.)

---

## Need Help?

If you encounter any issues not covered here:
1. Check the README.md file
2. Look through existing GitHub issues
3. Create a new issue with:
   - Your operating system
   - Python version
   - Error messages
   - Steps to reproduce

Happy coding! 🚀
