# Quick Start Guide

Get up and running with Face Attendance System in 5 minutes!

## 📋 Prerequisites

- Python 3.8 or higher installed
- Working webcam
- 2GB free disk space

## 🚀 Installation (5 Steps)

### Step 1: Clone the Repository
```bash
git clone https://github.com/yourusername/face-attendance-system.git
cd face-attendance-system
```

### Step 2: Create Virtual Environment (Optional but Recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Run System Test
```bash
python test_system.py
```

### Step 5: Start the Application
```bash
python main.py
```

## 📱 First Use

### 1. Register a Student (First Time)

1. Click **"Register New Student"**
2. Enter name: `John Doe`
3. Enter ID: `STU001`
4. Look at camera
5. Press **SPACE** 5 times to capture images
6. Wait for training to complete

### 2. Mark Attendance

1. Click **"Start Attendance"**
2. Look at camera
3. System automatically marks attendance
4. Press **Q** to stop

### 3. View Attendance

1. Click **"View Attendance"**
2. See today's attendance list
3. Check `database/attendance.csv` for full records

## 🎯 Quick Demo

Want to see how it works without setup?

```bash
python demo.py
```

Follow the interactive demo menu:
1. Face Detection Demo
2. Registration Demo
3. Recognition Demo
4. Attendance Report

## ⚡ Quick Commands

```bash
# Start main application
python main.py

# Run system tests
python test_system.py

# Run interactive demo
python demo.py

# Check Python version
python --version

# Check OpenCV version
python -c "import cv2; print(cv2.__version__)"
```

## 🔧 Common Issues & Quick Fixes

### Camera Not Working
```bash
# Try different camera index
# Edit main.py, line with cv2.VideoCapture(0)
# Change 0 to 1, 2, etc.
```

### Module Not Found
```bash
pip install opencv-contrib-python
pip install -r requirements.txt
```

### Low Accuracy
- Use better lighting
- Capture more training images (5-10)
- Keep face frontal
- Use higher quality camera

## 📊 What to Expect

### Accuracy
- **High quality images**: 95-100%
- **Standard webcam**: 85-95%
- **Poor lighting**: 75-85%

### Performance
- **Face detection**: Real-time (30+ fps)
- **Recognition**: < 1 second
- **Training**: 30-60 seconds per student

## 📁 Project Structure

```
face-attendance-system/
├── main.py              # Start here!
├── demo.py              # Try demos
├── test_system.py       # Test installation
├── utils/               # Core functionality
├── database/            # Your data goes here
├── models/              # Trained models saved here
└── README.md           # Full documentation
```

## 🎓 Learning Path

1. **Start**: Run `python main.py` and try basic features
2. **Explore**: Run `python demo.py` for detailed demos
3. **Customize**: Edit configuration in utils/ modules
4. **Advanced**: Read README.md for full documentation

## 💡 Tips for Best Results

1. **Good Lighting**: Natural light or bright indoor lighting
2. **Face Position**: Look directly at camera
3. **Image Quality**: Use 720p or better camera
4. **Training**: Capture 5-10 images with slight variations
5. **Stability**: Keep face still during capture

## 📝 Next Steps

After quick start:
1. Read [README.md](README.md) for complete documentation
2. Check [SETUP.md](SETUP.md) for detailed setup instructions
3. See [CONTRIBUTING.md](CONTRIBUTING.md) to contribute
4. Review [CHANGELOG.md](CHANGELOG.md) for version history

## 🆘 Need Help?

- **Documentation**: README.md (comprehensive guide)
- **Setup Issues**: SETUP.md (detailed troubleshooting)
- **GitHub Issues**: [Create an issue](https://github.com/yourusername/face-attendance-system/issues)
- **Email**: your.email@example.com

## 🎉 Success!

If you can see the GUI and register a student, you're all set!

Next: Try the demo script for a guided tour of all features.

```bash
python demo.py
```

---

**Estimated Time to First Success**: 5-10 minutes

**Having trouble?** Don't worry! Check SETUP.md for detailed troubleshooting or create an issue on GitHub.

Happy coding! 🚀
