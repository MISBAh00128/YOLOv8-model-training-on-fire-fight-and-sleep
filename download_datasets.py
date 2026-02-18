from roboflow import Roboflow
import os

# Your API key (replace with your actual key)
API_KEY = "ZAZPliqerqxxVNimTbVd"

# Initialize Roboflow
rf = Roboflow(api_key=API_KEY)

# Create datasets folder
os.makedirs("datasets", exist_ok=True)

print("=" * 50)
print("Starting dataset downloads...")
print("=" * 50)

# Download Fire Dataset
print("\n1. Downloading FIRE dataset...")
try:
    # REPLACE THIS with your fire dataset code
    fire_project = rf.workspace("leilamegdiche").project("fire-detection-rsqrr")
    fire_dataset = fire_project.version(1).download("yolov8", location="./datasets/fire")
    print("✓ Fire dataset downloaded!")
except Exception as e:
    print(f"✗ Error downloading fire dataset: {e}")

# Download Fighting Dataset
print("\n2. Downloading FIGHTING dataset...")
try:
    # REPLACE THIS with your fighting dataset code
    fight_project = rf.workspace("basketball-vmhkc").project("fight-detection-osqmq")
    fight_dataset = fight_project.version(1).download("yolov8", location="./datasets/fighting")
    print("✓ Fighting dataset downloaded!")
except Exception as e:
    print(f"✗ Error downloading fighting dataset: {e}")

# Download Sleeping Dataset
print("\n3. Downloading SLEEPING dataset...")
try:
    # REPLACE THIS with your sleeping dataset code
    sleep_project = rf.workspace("har-8wfza").project("sleeping-pwwzd")
    sleep_dataset = sleep_project.version(1).download("yolov8", location="./datasets/sleeping")
    print("✓ Sleeping dataset downloaded!")
except Exception as e:
    print(f"✗ Error downloading sleeping dataset: {e}")

print("\n" + "=" * 50)
print("All downloads complete!")
print("Check the 'datasets' folder")
print("=" * 50)