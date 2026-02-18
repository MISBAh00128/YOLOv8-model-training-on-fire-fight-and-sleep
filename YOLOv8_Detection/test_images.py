from ultralytics import YOLO

# Load model
model = YOLO('best.pt')

# Test on image
print("Testing on image...")
results = model('D:\YOLOv8_Project/test_image.jpeg')

# Show results
results[0].show()

# Save result
results[0].save('result.jpg')
print("✓ Result saved as result.jpg")