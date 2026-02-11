import cv2
import os
import tkinter as tk
from tkinter import simpledialog

# --- CONFIGURATION ---
video_path = '27cm_Modes/media/vi_0003_20260128_141113.mp4'  # Ensure this matches your file
output_folder = 'Captured_Modes'
# ---------------------

if not os.path.exists(output_folder):
    os.makedirs(output_folder)

# Initialize Tkinter but hide the main window (we only want the popup)
root = tk.Tk()
root.withdraw() 

cap = cv2.VideoCapture(video_path)
total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
current_frame = 0

print(f"Loaded video: {video_path} ({total_frames} frames)")
print("CONTROLS: [Arrows] = Navigate | [S] = Save (Popup) | [Q] = Quit")

# Create window
cv2.namedWindow('Laser Mode Selector', cv2.WINDOW_NORMAL)
cv2.resizeWindow('Laser Mode Selector', 800, 600)

while True:
    cap.set(cv2.CAP_PROP_POS_FRAMES, current_frame)
    ret, frame = cap.read()
    
    if not ret:
        current_frame = 0 # Loop if end reached
        continue

    # Display Frame Info
    display_img = frame.copy()
    cv2.putText(display_img, f"Frame: {current_frame}/{total_frames}", (30, 50), 
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    
    cv2.imshow('Laser Mode Selector', display_img)

    # Wait for key press
    key = cv2.waitKeyEx(0)

    # --- CONTROLS ---

    # SAVE: 's' key
    if key == ord('s'):
        # 1. Open a Dialog Box asking for the name
        mode_name = simpledialog.askstring("Save Frame", f"Enter Mode Name for Frame {current_frame}:\n(e.g., TEM00, TEM01*)")
        
        # 2. If they typed something and hit OK
        if mode_name:
            # Clean filename
            safe_label = "".join([c for c in mode_name if c.isalnum() or c in ('_', '-')])
            filename = f"27cm_{safe_label}_frame{current_frame}.png"
            save_path = os.path.join(output_folder, filename)
            
            # Save the clean frame (not the one with text overlay)
            cv2.imwrite(save_path, frame)
            print(f"Saved: {save_path}")
            
            # Visual Confirmation
            cv2.putText(display_img, f"SAVED: {safe_label}", (30, 100), 
                       cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 255), 3)
            cv2.imshow('Laser Mode Selector', display_img)
            cv2.waitKey(500) # Show confirmation for 0.5s

    # NEXT: Right Arrow or 'd'
    elif key == 2555904 or key == ord('d'):
        current_frame = min(current_frame + 1, total_frames - 1)
        
    # PREV: Left Arrow or 'a'
    elif key == 2424832 or key == ord('a'):
        current_frame = max(current_frame - 1, 0)
        
    # FAST FWD: Up Arrow or 'w'
    elif key == 2490368 or key == ord('w'):
        current_frame = min(current_frame + 30, total_frames - 1)
        
    # REWIND: Down Arrow or 'x'
    elif key == 2621440 or key == ord('x'):
        current_frame = max(current_frame - 30, 0)

    # QUIT: 'q' or ESC
    elif key == ord('q') or key == 27:
        break

cap.release()
cv2.destroyAllWindows()
root.destroy()