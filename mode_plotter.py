import matplotlib.pyplot as plt
import cv2
import os
import glob
import math

# --- CONFIGURATION ---
input_folder = 'Captured_Modes'
# ---------------------

def create_mode_grid(file_list, cavity_length):
    if not file_list:
        print(f"No files found for {cavity_length}!")
        return

    # 1. Sort alphabetiocaly based on the mode label part
    file_list.sort(key=lambda x: os.path.basename(x).split('_')[1])

    num_images = len(file_list)
    cols = 4
    rows = math.ceil(num_images / cols)

    # 2. Setup Plot
    plt.style.use('dark_background')
    # Adjusted figsize slightly to accommodate square aspect ratios better
    fig, axes = plt.subplots(rows, cols, figsize=(cols * 3, rows * 3.2))
    
    fig.suptitle(f"Cavity Modes at L = {cavity_length}", fontsize=20, color='white', fontweight='bold', y=0.99)

    axes_flat = axes.flatten() if num_images > 1 else [axes]

    for i, filepath in enumerate(file_list):
        # Load Image
        img = cv2.imread(filepath)
        if img is None: continue
        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        
        # --- NEW: CROP TO CENTER SQUARE ---
        h, w = img.shape[:2]
        # Find the smaller dimension
        min_dim = min(h, w)
        
        # Calculate the top-left corner to center the crop
        start_y = (h - min_dim) // 2
        start_x = (w - min_dim) // 2
        
        # Perform the slice
        img = img[start_y:start_y+min_dim, start_x:start_x+min_dim]
        # -----------------------------

        # --- PARSE FILENAME ---
        filename = os.path.basename(filepath)
        parts = filename.split('_')
        raw_label = parts[1]
        
        # Format label
        if raw_label.startswith('H'):
            display_label = f"Hermite {raw_label[1:]}"
        elif raw_label.startswith('L'):
            display_label = f"Laguerre {raw_label[1:]}"
        elif raw_label == "00":
            display_label = "TEM 00"
        else:
            display_label = raw_label

        # Plot
        ax = axes_flat[i]
        ax.imshow(img)
        ax.set_title(display_label, fontsize=12, fontweight='bold', color='white', pad=10)
        ax.axis('off')

    # Turn off empty subplots
    for j in range(i + 1, len(axes_flat)):
        axes_flat[j].axis('off')

    plt.tight_layout()
    output_filename = f"Modes_{cavity_length}_Square.png"
    plt.savefig(output_filename, dpi=300, facecolor='black')
    print(f"Saved square grid: {output_filename}")
    plt.show()

# --- MAIN EXECUTION ---

all_files = glob.glob(os.path.join(input_folder, "*.png"))

files_12cm = [f for f in all_files if "12cm" in os.path.basename(f)]
files_27cm = [f for f in all_files if "27cm" in os.path.basename(f)]

create_mode_grid(files_12cm, "12cm")
create_mode_grid(files_27cm, "27cm")