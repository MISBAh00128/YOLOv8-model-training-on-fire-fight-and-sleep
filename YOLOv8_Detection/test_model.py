from ultralytics import YOLO
import cv2

print("=" * 60)
print("TESTING TRAINED MODEL")
print("=" * 60)

# Load your trained model
print("\nLoading your trained model...")
model = YOLO('best.pt')
print("✓ Model loaded!")

print("\n" + "=" * 60)
print("Model can detect these classes:")
print("  0 = fire")
print("  1 = fighting")
print("  2 = sleeping")
print("=" * 60)

# Test on webcam
print("\nStarting webcam test...")
print("Press 'q' to quit")
print("=" * 60 + "\n")

# Open webcam (0 is default camera)
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("ERROR: Could not open webcam!")
    print("Make sure your webcam is connected")
    exit()

while True:
    # Read frame from webcam
    ret, frame = cap.read()
    
    if not ret:
        print("ERROR: Failed to grab frame")
        break
    
    # Run detection
    results = model(frame, conf=0.5)  # 0.5 = 50% confidence threshold
    
    # Draw results on frame
    annotated_frame = results[0].plot()
    
    # Show the frame
    cv2.imshow('YOLOv8 Detection - Press Q to Quit', annotated_frame)
    
    # Quit on 'q' key
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release everything
cap.release()
cv2.destroyAllWindows()

print("\n" + "=" * 60)
print("Test complete!")
print("=" * 60)