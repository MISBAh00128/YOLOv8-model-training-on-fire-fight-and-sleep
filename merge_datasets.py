import os
import shutil

print("=" * 60)
print("MERGING DATASETS - Fire, Fighting, Sleeping")
print("=" * 60)

# Create final dataset structure
print("\nCreating folder structure...")
os.makedirs("final_dataset/images/train", exist_ok=True)
os.makedirs("final_dataset/images/val", exist_ok=True)
os.makedirs("final_dataset/labels/train", exist_ok=True)
os.makedirs("final_dataset/labels/val", exist_ok=True)
print("✓ Folders created!")

# Define your datasets and their class IDs
datasets = {
    "fire": {"path": "./datasets/fire", "class_id": 0},
    "fighting": {"path": "./datasets/fighting", "class_id": 1},
    "sleeping": {"path": "./datasets/sleeping", "class_id": 2}
}

def find_split_folders(dataset_path, split_name):
    """Find where images and labels are stored for a given split"""
    
    # Try different possible folder structures
    possibilities = [
        (f"{dataset_path}/{split_name}/images", f"{dataset_path}/{split_name}/labels"),
        (f"{dataset_path}/images/{split_name}", f"{dataset_path}/labels/{split_name}"),
        (f"{dataset_path}/train/images" if split_name == "train" else f"{dataset_path}/valid/images",
         f"{dataset_path}/train/labels" if split_name == "train" else f"{dataset_path}/valid/labels"),
        (f"{dataset_path}/images/train" if split_name == "train" else f"{dataset_path}/images/valid",
         f"{dataset_path}/labels/train" if split_name == "train" else f"{dataset_path}/labels/valid"),
    ]
    
    for img_path, lbl_path in possibilities:
        if os.path.exists(img_path):
            return img_path, lbl_path
    
    return None, None

def copy_files(source_dataset, class_id, dataset_name, split="train"):
    """Copy images and update labels with correct class ID"""
    
    # Find the correct folders
    src_img, src_lbl = find_split_folders(source_dataset, split)
    
    if src_img is None:
        print(f"  ⚠ Warning: Could not find {split} images for {dataset_name}, skipping...")
        return 0
    
    if not os.path.exists(src_img):
        print(f"  ⚠ Warning: {src_img} not found, skipping...")
        return 0
    
    # Destination folders (always use "val" not "valid")
    dst_img = f"final_dataset/images/{'val' if split in ['val', 'valid'] else split}"
    dst_lbl = f"final_dataset/labels/{'val' if split in ['val', 'valid'] else split}"
    
    files_copied = 0
    
    # Get all image files
    image_files = [f for f in os.listdir(src_img) 
                   if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
    
    print(f"  Found {len(image_files)} images in {split} split")
    
    for img_file in image_files:
        try:
            # Create unique filename to avoid overwriting
            new_img_name = f"{dataset_name}_{split}_{img_file}"
            
            # Copy image
            shutil.copy(
                os.path.join(src_img, img_file),
                os.path.join(dst_img, new_img_name)
            )
            
            # Find corresponding label file
            label_file = os.path.splitext(img_file)[0] + '.txt'
            src_label_path = os.path.join(src_lbl, label_file)
            
            new_label_name = f"{dataset_name}_{split}_{label_file}"
            dst_label_path = os.path.join(dst_lbl, new_label_name)
            
            if os.path.exists(src_label_path):
                # Read original label
                with open(src_label_path, 'r') as f:
                    lines = f.readlines()
                
                # Update class ID (first number in each line)
                new_lines = []
                for line in lines:
                    parts = line.strip().split()
                    if len(parts) >= 5:  # Valid YOLO format
                        parts[0] = str(class_id)  # Change class ID
                        new_lines.append(' '.join(parts) + '\n')
                
                # Write updated label
                with open(dst_label_path, 'w') as f:
                    f.writelines(new_lines)
                
                files_copied += 1
            else:
                # Create empty label if not found (some images might not have objects)
                with open(dst_label_path, 'w') as f:
                    pass
                files_copied += 1
                
        except Exception as e:
            print(f"  ⚠ Error copying {img_file}: {e}")
            continue
    
    return files_copied

# Process each dataset
total_train = 0
total_val = 0

for dataset_name, info in datasets.items():
    print(f"\n📁 Processing {dataset_name.upper()} dataset...")
    
    # Copy training images
    print(f"  Processing training split...")
    train_count = copy_files(info["path"], info["class_id"], dataset_name, "train")
    print(f"  ✓ Train: {train_count} images copied")
    total_train += train_count
    
    # Copy validation images (try both "val" and "valid")
    print(f"  Processing validation split...")
    val_count = copy_files(info["path"], info["class_id"], dataset_name, "val")
    
    if val_count == 0:
        val_count = copy_files(info["path"], info["class_id"], dataset_name, "valid")
    
    print(f"  ✓ Val: {val_count} images copied")
    total_val += val_count

# Create data.yaml file
print("\n📝 Creating data.yaml file...")
yaml_content = f"""train: ./final_dataset/images/train
val: ./final_dataset/images/val

nc: 3
names: ['fire', 'fighting', 'sleeping']
"""

with open('final_dataset/data.yaml', 'w') as f:
    f.write(yaml_content)

print("✓ data.yaml created!")

# Summary
print("\n" + "=" * 60)
print("MERGE COMPLETE!")
print("=" * 60)
print(f"Total Training Images: {total_train}")
print(f"Total Validation Images: {total_val}")
print(f"Total Images: {total_train + total_val}")
print("\nYour merged dataset is in: final_dataset/")
print("\nClass mapping:")
print("  0 = fire")
print("  1 = fighting")
print("  2 = sleeping")
print("=" * 60)
