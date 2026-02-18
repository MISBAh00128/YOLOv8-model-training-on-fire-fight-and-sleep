# YOLOv8 Object Detection System - Fire, Fighting & Sleeping Detection

Complete implementation guide for running the trained YOLOv8 model on laptop webcam and Raspberry Pi 4.

---

## 📋 Table of Contents

1. [Project Overview](#project-overview)
2. [System Requirements](#system-requirements)
3. [Part A: Running on Laptop/PC (Software Level)](#part-a-running-on-laptoppc-software-level)
4. [Part B: Running on Raspberry Pi 4 (Hardware Level)](#part-b-running-on-raspberry-pi-4-hardware-level)
5. [Troubleshooting](#troubleshooting)
6. [FAQ](#faq)

---

## 🎯 Project Overview

This system detects three scenarios in real-time:
- 🔥 **Fire Detection** - Identifies fire and flames
- 👊 **Fighting Detection** - Detects violent/fighting behavior
- 😴 **Sleeping Detection** - Identifies sleeping/drowsy persons

**Model:** YOLOv8 nano (3.2M parameters)  
**Accuracy:** 73% mAP@0.5  
**Classes:** 3 (fire=0, fighting=1, sleeping=2)

---

## 💻 System Requirements

### For Laptop/PC:
- **OS:** Windows 10/11, macOS, or Linux
- **RAM:** Minimum 4GB (8GB recommended)
- **Storage:** 2GB free space
- **Camera:** Built-in webcam or USB camera
- **Python:** 3.8 or higher
- **Internet:** Required for initial setup

### For Raspberry Pi 4:
- **Hardware:** Raspberry Pi 4 Model B (4GB or 8GB RAM recommended)
- **Storage:** 32GB microSD card (Class 10)
- **Power:** 5V 3A USB-C power supply
- **Camera:** USB webcam or Pi Camera Module v2
- **Peripherals:** HDMI monitor, keyboard, mouse (for setup)
- **Optional:** Active buzzer, LEDs, breadboard for alerts

---

# Part A: Running on Laptop/PC (Software Level)

Follow these steps to run the detection system on your laptop using webcam.

---

## Step 1: Install Python

### Windows:
1. Go to https://www.python.org/downloads/
2. Download Python 3.11 or 3.10 (recommended)
3. Run the installer
4. ⚠️ **IMPORTANT:** Check "Add Python to PATH" during installation
5. Click "Install Now"
6. Verify installation:
   ```bash
   python --version
   ```
   Should show: `Python 3.11.x` or `3.10.x`

### macOS:
1. Install Homebrew (if not installed):
   ```bash
   /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
   ```
2. Install Python:
   ```bash
   brew install python@3.11
   ```
3. Verify:
   ```bash
   python3 --version
   ```

### Linux (Ubuntu/Debian):
```bash
sudo apt update
sudo apt install python3 python3-pip
python3 --version
```

---

## Step 2: Create Project Folder

### Windows:
1. Open File Explorer
2. Navigate to your desired location (e.g., Desktop or Documents)
3. Right-click → New → Folder
4. Name it: `YOLOv8_Detection`
5. Open Command Prompt:
   - Press `Windows Key + R`
   - Type: `cmd`
   - Press Enter
6. Navigate to folder:
   ```bash
   cd Desktop\YOLOv8_Detection
   ```

### macOS/Linux:
```bash
mkdir ~/YOLOv8_Detection
cd ~/YOLOv8_Detection
```

---

## Step 3: Install Required Libraries

Copy and paste these commands one by one in your terminal/command prompt:

### Windows:
```bash
pip install ultralytics
pip install opencv-python
pip install torch torchvision
```

### macOS/Linux:
```bash
pip3 install ultralytics
pip3 install opencv-python
pip3 install torch torchvision
```

**Wait for installation to complete (5-10 minutes)**

### Verify Installation:
```bash
python -c "from ultralytics import YOLO; print('✓ Ultralytics installed')"
python -c "import cv2; print('✓ OpenCV installed')"
python -c "import torch; print('✓ PyTorch installed')"
```

You should see three checkmarks.

---

## Step 4: Download the Trained Model

1. Locate your `best.pt` file (the trained model file)
2. Copy it to your project folder: `YOLOv8_Detection/`
3. Verify the file is there:
   
   **Windows:**
   ```bash
   dir
   ```
   
   **macOS/Linux:**
   ```bash
   ls -la
   ```

You should see `best.pt` in the list.

---

## Step 5: Create Detection Script

Create a new file called `detect_webcam.py` in your project folder.

### Windows:
1. Right-click in the folder → New → Text Document
2. Name it: `detect_webcam.py` (delete the .txt extension)
3. Right-click the file → Edit with Notepad

### macOS/Linux:
```bash
nano detect_webcam.py
```

**Copy and paste this code:**

```python
from ultralytics import YOLO
import cv2
import time
from datetime import datetime

print("=" * 60)
print("YOLOv8 DETECTION SYSTEM - Fire, Fighting, Sleeping")
print("=" * 60)

# Load your trained model
print("\nLoading model...")
try:
    model = YOLO('best.pt')
    print("✓ Model loaded successfully!")
except Exception as e:
    print(f"❌ Error loading model: {e}")
    print("Make sure 'best.pt' is in the same folder as this script")
    exit()

# Model information
print("\nDetection Classes:")
print("  0 = 🔥 Fire")
print("  1 = 👊 Fighting")
print("  2 = 😴 Sleeping")
print("\nConfidence Threshold: 50%")

# Open webcam
print("\nOpening webcam...")
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("❌ ERROR: Cannot access webcam!")
    print("Solutions:")
    print("  1. Check if webcam is connected")
    print("  2. Close other apps using webcam (Zoom, Skype, etc.)")
    print("  3. Try changing camera index: cv2.VideoCapture(1)")
    exit()

# Set camera resolution (optional - adjust for your camera)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

print("✓ Webcam opened successfully!")
print("\n" + "=" * 60)
print("DETECTION RUNNING")
print("=" * 60)
print("Press 'Q' to quit")
print("Press 'S' to save screenshot")
print("=" * 60 + "\n")

# FPS calculation
fps_start_time = time.time()
fps_counter = 0
fps = 0

# Detection log
detections_log = []

while True:
    # Read frame from webcam
    ret, frame = cap.read()
    
    if not ret:
        print("Failed to grab frame")
        break
    
    # Run YOLOv8 detection
    results = model(frame, conf=0.5, verbose=False)
    
    # Draw bounding boxes and labels on frame
    annotated_frame = results[0].plot()
    
    # Calculate FPS
    fps_counter += 1
    if fps_counter >= 20:
        fps = fps_counter / (time.time() - fps_start_time)
        fps_start_time = time.time()
        fps_counter = 0
    
    # Add FPS text to frame
    cv2.putText(annotated_frame, f'FPS: {fps:.1f}', (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    
    # Display the frame
    cv2.imshow('YOLOv8 Detection - Press Q to Quit, S to Save', annotated_frame)
    
    # Check for detections and print alerts
    for box in results[0].boxes:
        class_id = int(box.cls[0])
        confidence = float(box.conf[0])
        class_name = model.names[class_id]
        
        # Log detection
        timestamp = datetime.now().strftime("%H:%M:%S")
        
        if class_id == 0 and confidence > 0.6:  # Fire
            alert_msg = f"[{timestamp}] 🔥 FIRE DETECTED! Confidence: {confidence:.1%}"
            print(alert_msg)
            detections_log.append(alert_msg)
            
        elif class_id == 1 and confidence > 0.6:  # Fighting
            alert_msg = f"[{timestamp}] 👊 FIGHTING DETECTED! Confidence: {confidence:.1%}"
            print(alert_msg)
            detections_log.append(alert_msg)
            
        elif class_id == 2 and confidence > 0.6:  # Sleeping
            alert_msg = f"[{timestamp}] 😴 SLEEPING DETECTED! Confidence: {confidence:.1%}"
            print(alert_msg)
            detections_log.append(alert_msg)
    
    # Key controls
    key = cv2.waitKey(1) & 0xFF
    
    if key == ord('q') or key == ord('Q'):
        print("\nQuitting...")
        break
    elif key == ord('s') or key == ord('S'):
        # Save screenshot
        filename = f"detection_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
        cv2.imwrite(filename, annotated_frame)
        print(f"✓ Screenshot saved: {filename}")

# Cleanup
cap.release()
cv2.destroyAllWindows()

# Print summary
print("\n" + "=" * 60)
print("DETECTION STOPPED")
print("=" * 60)
print(f"Total detections logged: {len(detections_log)}")

if detections_log:
    print("\nDetection Summary:")
    for log in detections_log[-10:]:  # Show last 10 detections
        print(log)

print("\n✓ Program ended successfully")
```

**Save the file:**
- **Notepad (Windows):** File → Save
- **Nano (macOS/Linux):** Press `Ctrl+X`, then `Y`, then `Enter`

---

## Step 6: Run the Detection System

Make sure you're in the project folder, then run:

### Windows:
```bash
python detect_webcam.py
```

### macOS/Linux:
```bash
python3 detect_webcam.py
```

**What happens:**
1. Model loads (takes 5-10 seconds)
2. Webcam opens
3. Detection window appears
4. System detects fire, fighting, sleeping in real-time
5. Alerts appear in terminal

**Controls:**
- Press **Q** to quit
- Press **S** to save a screenshot
- Detections are logged with timestamps

---

## Step 7: Testing the System

Test with these methods:

### Fire Detection:
- Show images of fire on your phone/screen
- Light a candle (safely!)
- Display fire videos

### Fighting Detection:
- Play fighting/action videos
- Show images of people fighting

### Sleeping Detection:
- Close your eyes and tilt head
- Show images of people sleeping
- Pretend to sleep in front of camera

---

## Expected Performance on Laptop:

- **FPS:** 15-30 (depends on your CPU/GPU)
- **Detection Confidence:** 50-95%
- **Latency:** 50-200ms per frame

---

# Part B: Running on Raspberry Pi 4 (Hardware Level)

Complete guide for deploying on Raspberry Pi 4 with hardware integration.

---

## Step 1: Prepare Raspberry Pi Hardware

### What You Need:
1. **Raspberry Pi 4 Model B** (4GB or 8GB RAM)
2. **MicroSD card** (32GB minimum, Class 10)
3. **USB-C Power Supply** (5V 3A - IMPORTANT!)
4. **Micro HDMI to HDMI cable**
5. **USB Webcam** OR **Pi Camera Module v2**
6. **Keyboard + Mouse** (USB)
7. **Monitor** with HDMI input
8. **Computer** (for SD card setup)

### Optional Hardware (for alerts):
- Active buzzer module
- LED lights (red for fire, yellow for alert)
- Breadboard and jumper wires (female-to-female)
- 220Ω resistors (for LEDs)

---

## Step 2: Install Raspberry Pi OS

### 2.1: Download Raspberry Pi Imager

**On your computer:**
1. Go to: https://www.raspberrypi.com/software/
2. Download **Raspberry Pi Imager** for your OS (Windows/Mac/Linux)
3. Install and open it

### 2.2: Flash the OS

1. Insert microSD card into your computer (use adapter if needed)
2. Open Raspberry Pi Imager
3. Click **"Choose Device"** → Select **"Raspberry Pi 4"**
4. Click **"Choose OS"** → Select **"Raspberry Pi OS (64-bit)"** (first option)
5. Click **"Choose Storage"** → Select your microSD card
6. Click **"Next"**
7. Click **"Edit Settings"** in the popup

### 2.3: Configure Settings (IMPORTANT)

**In the "General" tab:**
- Set hostname: `raspberrypi`
- ✅ Check "Set username and password"
  - Username: `pi`
  - Password: `raspberry` (or choose your own)
- ✅ Check "Configure wireless LAN" (if using WiFi)
  - SSID: Your WiFi name
  - Password: Your WiFi password
  - Country: Select your country
- Set locale settings:
  - Timezone: Your timezone
  - Keyboard layout: Your keyboard

**In the "Services" tab:**
- ✅ Check "Enable SSH"
- Select "Use password authentication"

8. Click **"Save"**
9. Click **"Yes"** to apply settings
10. Click **"Yes"** to erase and write (⚠️ This deletes everything on SD card!)
11. Wait 10-20 minutes for writing + verification
12. Click **"Continue"** when done
13. Remove SD card safely

---

## Step 3: First Boot of Raspberry Pi

1. Insert the microSD card into Raspberry Pi (slot on bottom)
2. Connect in this order:
   - Keyboard → USB port
   - Mouse → USB port
   - Monitor → Micro HDMI port (use HDMI0, closest to USB-C)
   - **Power last** → USB-C port
3. Pi boots automatically (green LED flashes)
4. Wait 1-2 minutes for first boot
5. You'll see the desktop!

### If No Display:
- Check HDMI cable connections
- Try other Micro HDMI port
- Try different HDMI cable
- Ensure monitor input is set to HDMI

---

## Step 4: Update Raspberry Pi System

Open Terminal (black icon at top):

```bash
# Update package list
sudo apt update

# Upgrade all packages (takes 10-20 minutes)
sudo apt upgrade -y

# Reboot
sudo reboot
```

Wait for Pi to restart.

---

## Step 5: Install Required Software on Pi

After reboot, open Terminal again:

### 5.1: Install Python Dependencies

```bash
# Install pip and OpenCV
sudo apt install -y python3-pip python3-opencv

# Verify installation
python3 --version
```

Should show Python 3.11 or higher.

### 5.2: Install Ultralytics YOLOv8

```bash
# Install Ultralytics (takes 15-20 minutes on Pi)
pip3 install ultralytics --break-system-packages

# This is NORMAL and REQUIRED on Raspberry Pi OS
# The --break-system-packages flag is needed
```

**Wait patiently** - this takes time on Raspberry Pi!

### 5.3: Verify Installation

```bash
python3 -c "from ultralytics import YOLO; print('✓ YOLO installed')"
python3 -c "import cv2; print('✓ OpenCV installed')"
```

Both should show checkmarks.

---

## Step 6: Transfer Model to Raspberry Pi

You need to get `best.pt` onto your Raspberry Pi.

### Method 1: USB Drive (Easiest)

**On your computer:**
1. Copy `best.pt` to a USB drive
2. Safely eject USB drive

**On Raspberry Pi:**
1. Plug USB drive into Pi
2. Wait 5 seconds
3. File Manager will show the USB drive
4. Open USB drive
5. Copy `best.pt`
6. Navigate to `/home/pi/` in File Manager
7. Paste `best.pt` there
8. Eject USB drive

### Method 2: Network Transfer (If on same WiFi)

**On your computer:**

**Windows:**
1. Download WinSCP: https://winscp.net/
2. Install and open
3. Connect to:
   - Host: `raspberrypi.local`
   - Username: `pi`
   - Password: (your password)
4. Drag `best.pt` to `/home/pi/`

**Mac/Linux:**
```bash
scp best.pt pi@raspberrypi.local:/home/pi/
```
Enter password when prompted.

### Method 3: Download from Cloud

If you uploaded `best.pt` to Google Drive/Dropbox:

**On Raspberry Pi:**
1. Open Chromium browser
2. Go to your cloud storage
3. Download `best.pt`
4. Move from Downloads to `/home/pi/`

### Verify File is There:

```bash
cd /home/pi
ls -lh best.pt
```

Should show the file with size around 6MB.

---

## Step 7: Connect Camera to Raspberry Pi

### Option A: USB Webcam

1. Plug USB webcam into any USB port (blue USB 3.0 recommended)
2. Wait 5 seconds
3. Check if detected:
   ```bash
   ls /dev/video*
   ```
   Should show: `/dev/video0`

### Option B: Pi Camera Module

1. **Power off Pi:** `sudo shutdown now`
2. Locate camera connector (near HDMI ports)
3. Pull up the black plastic clip gently
4. Insert camera ribbon cable (blue side facing USB ports)
5. Push down the clip to lock
6. Power on Pi
7. Enable camera:
   ```bash
   sudo raspi-config
   ```
8. Navigate: **Interface Options** → **Camera** → **Enable**
9. Reboot: `sudo reboot`

---

## Step 8: Create Detection Script on Pi

Open Terminal:

```bash
cd /home/pi
nano detect_pi.py
```

**Copy and paste this code:**

```python
from ultralytics import YOLO
import cv2
import time
from datetime import datetime

# Optional: GPIO for hardware alerts
try:
    import RPi.GPIO as GPIO
    GPIO_AVAILABLE = True
    # Setup GPIO pins
    BUZZER_PIN = 17  # Physical pin 11
    LED_PIN = 27     # Physical pin 13
    GPIO.setmode(GPIO.BCM)
    GPIO.setup(BUZZER_PIN, GPIO.OUT)
    GPIO.setup(LED_PIN, GPIO.OUT)
    GPIO.output(BUZZER_PIN, GPIO.LOW)
    GPIO.output(LED_PIN, GPIO.LOW)
except ImportError:
    GPIO_AVAILABLE = False

print("=" * 60)
print("RASPBERRY PI DETECTION SYSTEM")
print("Fire, Fighting, and Sleeping Detection")
print("=" * 60)

# Load model
print("\nLoading model (may take 30 seconds on Pi)...")
try:
    model = YOLO('/home/pi/best.pt')
    print("✓ Model loaded!")
except Exception as e:
    print(f"❌ Error: {e}")
    print("Make sure best.pt is in /home/pi/")
    exit()

print("\nDetection classes:")
print("  0 = 🔥 Fire")
print("  1 = 👊 Fighting")
print("  2 = 😴 Sleeping")

# Open camera
print("\nOpening camera...")
cap = cv2.VideoCapture(0)

# Optimize for Raspberry Pi
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 320)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 240)
cap.set(cv2.CAP_PROP_FPS, 20)

if not cap.isOpened():
    print("❌ Camera error!")
    print("Check: ls /dev/video*")
    exit()

print("✓ Camera ready!")
print("\n" + "=" * 60)
print("DETECTION ACTIVE - Press Q to quit")
print("=" * 60 + "\n")

fps_start = time.time()
fps_counter = 0
fps = 0
last_alert = 0  # Cooldown for alerts

while True:
    ret, frame = cap.read()
    
    if not ret:
        print("Frame grab failed")
        continue
    
    # Run detection (optimized for Pi)
    results = model(frame, conf=0.5, imgsz=320, verbose=False)
    
    # Annotate frame
    annotated = results[0].plot()
    
    # Calculate FPS
    fps_counter += 1
    if fps_counter >= 30:
        fps = fps_counter / (time.time() - fps_start)
        fps_start = time.time()
        fps_counter = 0
        print(f"📊 FPS: {fps:.1f}")
    
    # Add FPS to frame
    cv2.putText(annotated, f'FPS: {fps:.1f}', (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
    
    # Display
    cv2.imshow('Detection - Press Q to Quit', annotated)
    
    # Check detections
    current_time = time.time()
    
    for box in results[0].boxes:
        class_id = int(box.cls[0])
        confidence = float(box.conf[0])
        
        # Fire detection with buzzer
        if class_id == 0 and confidence > 0.6:
            if current_time - last_alert > 5:  # 5 sec cooldown
                timestamp = datetime.now().strftime("%H:%M:%S")
                print(f"[{timestamp}] 🔥 FIRE! {confidence:.1%}")
                
                if GPIO_AVAILABLE:
                    # Buzzer alarm: 3 beeps
                    for _ in range(3):
                        GPIO.output(BUZZER_PIN, GPIO.HIGH)
                        time.sleep(0.2)
                        GPIO.output(BUZZER_PIN, GPIO.LOW)
                        time.sleep(0.1)
                
                last_alert = current_time
        
        # Fighting detection with LED
        elif class_id == 1 and confidence > 0.6:
            timestamp = datetime.now().strftime("%H:%M:%S")
            print(f"[{timestamp}] 👊 FIGHTING! {confidence:.1%}")
            
            if GPIO_AVAILABLE:
                GPIO.output(LED_PIN, GPIO.HIGH)
                time.sleep(1)
                GPIO.output(LED_PIN, GPIO.LOW)
        
        # Sleeping detection
        elif class_id == 2 and confidence > 0.6:
            timestamp = datetime.now().strftime("%H:%M:%S")
            print(f"[{timestamp}] 😴 SLEEPING {confidence:.1%}")
    
    # Quit on Q
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Cleanup
cap.release()
cv2.destroyAllWindows()

if GPIO_AVAILABLE:
    GPIO.cleanup()

print("\n✓ System stopped")
```

**Save:**
- Press `Ctrl + X`
- Press `Y`
- Press `Enter`

---

## Step 9: Run Detection on Raspberry Pi

```bash
python3 detect_pi.py
```

**What happens:**
1. Model loads (20-30 seconds on Pi)
2. Camera starts
3. Detection window opens
4. System detects in real-time at 2-5 FPS
5. If fire detected → Buzzer beeps (if connected)
6. Press Q to quit

---

## Step 10: Optional - Add Hardware Alerts

### Connect Buzzer (Fire Alert)

**Components needed:**
- Active buzzer module
- 2 female-to-female jumper wires

**Connections:**
1. Buzzer **VCC (+)** → Pi **Pin 11** (GPIO 17)
2. Buzzer **GND (-)** → Pi **Pin 6** (GND)

**GPIO Pin Layout Reference:**
```
Pin 1  (3.3V)     Pin 2  (5V)
Pin 3  (GPIO 2)   Pin 4  (5V)
Pin 5  (GPIO 3)   Pin 6  (GND)  ← Buzzer GND
Pin 7  (GPIO 4)   Pin 8  (GPIO 14)
Pin 9  (GND)      Pin 10 (GPIO 15)
Pin 11 (GPIO 17)  Pin 12 (GPIO 18) ← Buzzer VCC
...
```

### Connect LED (Status Indicator)

**Components needed:**
- LED (any color)
- 220Ω resistor
- 2 jumper wires

**Connections:**
1. LED long leg (+) → Resistor → Pi **Pin 13** (GPIO 27)
2. LED short leg (-) → Pi **Pin 14** (GND)

The script will automatically use these if GPIO is available!

---

## Step 11: Auto-Start on Boot (Optional)

To run detection automatically when Pi boots:

```bash
# Edit crontab
crontab -e

# Select nano editor (press 1)

# Add this line at the bottom:
@reboot sleep 30 && cd /home/pi && python3 detect_pi.py &

# Save: Ctrl+X, Y, Enter

# Reboot to test
sudo reboot
```

Detection starts 30 seconds after boot!

---

## Expected Performance on Raspberry Pi 4:

- **FPS:** 2-5 frames per second
- **Latency:** 300-500ms per frame
- **CPU Usage:** 60-80%
- **RAM Usage:** 1.5-2.5GB / 4GB
- **Temperature:** 65-70°C (use heatsink!)

---

# 🔧 Troubleshooting

## Common Issues on Laptop/PC:

### "ModuleNotFoundError: No module named 'ultralytics'"
**Solution:**
```bash
pip install ultralytics
# Or try:
pip3 install ultralytics
```

### "Cannot access webcam" / Black screen
**Solutions:**
1. Close all apps using webcam (Zoom, Skype, Teams)
2. Try different camera index:
   ```python
   cap = cv2.VideoCapture(1)  # Try 1, 2, 3
   ```
3. Check Windows Camera app works
4. Update camera drivers

### Model not loading / "FileNotFoundError"
**Solutions:**
1. Make sure `best.pt` is in same folder as script
2. Check file name is exactly `best.pt` (not `best.pt.pt`)
3. Use full path:
   ```python
   model = YOLO('C:/Users/YourName/Desktop/YOLOv8_Detection/best.pt')
   ```

### Low FPS on laptop
**Solutions:**
1. Reduce resolution:
   ```python
   results = model(frame, conf=0.5, imgsz=320)  # Instead of 640
   ```
2. Close other programs
3. Update GPU drivers

---

## Common Issues on Raspberry Pi:

### "No module named 'ultralytics'"
**Solution:**
```bash
pip3 install ultralytics --break-system-packages
# The flag is REQUIRED on Pi OS
```

### Camera not detected
**USB Camera:**
```bash
ls /dev/video*
# Should show /dev/video0
# If not, try different USB port or camera
```

**Pi Camera:**
```bash
sudo raspi-config
# Interface Options → Camera → Enable → Reboot
```

### Very low FPS (< 1 FPS)
**Solutions:**
1. Already using 320x320 in the script
2. Overclock Pi (advanced):
   ```bash
   sudo raspi-config
   # Performance Options → Overclock → Modest
   ```
3. Close other programs
4. Use YOLOv8n (we already are!)

### Pi overheating / throttling
**Solutions:**
1. Add heatsinks to chips
2. Add cooling fan
3. Improve ventilation
4. Check temperature:
   ```bash
   vcgencmd measure_temp
   ```
   Should be < 80°C

### "Out of memory" error
**Solutions:**
1. Increase swap:
   ```bash
   sudo dphys-swapfile swapoff
   sudo nano /etc/dphys-swapfile
   # Change CONF_SWAPSIZE=100 to CONF_SWAPSIZE=2048
   sudo dphys-swapfile setup
   sudo dphys-swapfile swapon
   sudo reboot
   ```

### GPIO not working
**Solution:**
```bash
pip3 install RPi.GPIO --break-system-packages
sudo usermod -a -G gpio pi
sudo reboot
```

### No display on monitor
**Solutions:**
1. Use HDMI0 port (closest to USB-C power)
2. Try different HDMI cable
3. Check monitor input source
4. Try different monitor

---

# ❓ FAQ

### Q: Can I use this without GPU?
**A:** Yes! It works on CPU. Just slower (5-15 FPS on laptop, 2-5 FPS on Pi).

### Q: Can I use multiple cameras?
**A:** Yes, modify the code:
```python
cap1 = cv2.VideoCapture(0)  # Camera 1
cap2 = cv2.VideoCapture(1)  # Camera 2
```

### Q: How accurate is the detection?
**A:** 73% mAP overall. Fire: 79%, Fighting: 69%, Sleeping: 71%.

### Q: Can I retrain the model with my own data?
**A:** Yes! Add your images to the dataset and retrain using Google Colab.

### Q: Does it work in the dark?
**A:** Performance degrades in low light. Use IR camera or additional lighting.

### Q: Can I add email/SMS alerts?
**A:** Yes! Add this to the fire detection section:
```python
import smtplib
# Configure email settings
# Send email when fire detected
```

### Q: How much does Raspberry Pi setup cost?
**A:** $100-150 total (Pi $35-75, SD card $8, power $8, camera $15-30, accessories $20-30)

### Q: Can I use Raspberry Pi 3 or Zero?
**A:** Pi 3: Works but slower (< 2 FPS)  
Pi Zero: Too slow, not recommended

### Q: How to save detections to file?
**A:** Add to the code:
```python
with open('detections.txt', 'a') as f:
    f.write(f"{timestamp}: Fire detected\\n")
```

### Q: Can I run this 24/7?
**A:** Yes, but ensure:
1. Good cooling for Pi
2. Stable power supply
3. Monitor system temperature
4. Use auto-restart on crash

---

# 📚 Additional Resources

- **YOLOv8 Documentation:** https://docs.ultralytics.com/
- **Raspberry Pi Docs:** https://www.raspberrypi.org/documentation/
- **OpenCV Tutorials:** https://docs.opencv.org/
- **GPIO Pin Layout:** https://pinout.xyz/

---

# 📝 Quick Command Reference

## Laptop Commands:
```bash
# Navigate to project
cd YOLOv8_Detection

# Run detection
python detect_webcam.py

# Check installations
pip list | grep ultralytics
pip list | grep opencv
```

## Raspberry Pi Commands:
```bash
# Navigate home
cd /home/pi

# Run detection
python3 detect_pi.py

# Check camera
ls /dev/video*

# Check temperature
vcgencmd measure_temp

# Check memory
free -h

# Restart Pi
sudo reboot

# Shutdown Pi
sudo shutdown now
```

---

# 🎯 Summary Checklist

## Laptop Setup:
- [ ] Python 3.8+ installed
- [ ] Libraries installed (ultralytics, opencv, torch)
- [ ] best.pt file in project folder
- [ ] detect_webcam.py script created
- [ ] Webcam working
- [ ] Detection running successfully

## Raspberry Pi Setup:
- [ ] Raspberry Pi OS flashed to SD card
- [ ] Pi booted successfully
- [ ] System updated
- [ ] Libraries installed
- [ ] best.pt transferred to /home/pi/
- [ ] Camera connected and detected
- [ ] detect_pi.py script created
- [ ] Detection running at 2-5 FPS
- [ ] Optional: GPIO hardware connected

---

**🎉 Congratulations! Your detection system is now running!**

For questions or issues, refer to the Troubleshooting section above.

---

**Project:** YOLOv8 Fire/Fighting/Sleeping Detection  
**Model:** YOLOv8 nano (3.2M parameters)  
**Accuracy:** 73% mAP@0.5  
**Last Updated:** February 2026
