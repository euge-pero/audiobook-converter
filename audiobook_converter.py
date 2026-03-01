import os
import subprocess
import tkinter as tk
from tkinter import filedialog, messagebox

def find_ffmpeg():
    # Homebrew installs ffmpeg in different paths for Intel and Apple Silicon (M1/M2/M3)
    paths = ['/opt/homebrew/bin/ffmpeg', '/usr/local/bin/ffmpeg']
    for path in paths:
        if os.path.exists(path):
            return path
    return 'ffmpeg' # Fallback to PATH if not found in default Homebrew locations

def merge_audios():
    # 1. Select files
    files = filedialog.askopenfilenames(
        title="Select audio files in order (mp3, m4b)",
        filetypes=[("Audio Files", "*.mp3 *.m4b")]
    )
    
    if not files:
        return

    # Sort files alphabetically to ensure correct order
    files = sorted(files)

    # 2. Select save location
    output_file = filedialog.asksaveasfilename(
        title="Save audiobook as...",
        defaultextension=".m4b",
        filetypes=[("Audiobook", "*.m4b")]
    )

    if not output_file:
        return

    # 3. Create temporary list for FFmpeg
    temp_list = os.path.join(os.path.dirname(output_file), "temp_list.txt")

    try:
        btn.config(text="Processing... Please wait!", state=tk.DISABLED)
        root.update()

        with open(temp_list, "w") as f:
            for file in files:
                f.write(f"file '{file}'\n")

        ffmpeg_path = find_ffmpeg()
        
        # 4. Run FFmpeg
        command = [
            ffmpeg_path, '-y', '-f', 'concat', '-safe', '0', 
            '-i', temp_list, '-c:a', 'aac', '-b:a', '128k', 
            '-vn', output_file
        ]

        subprocess.run(command, check=True)
        messagebox.showinfo("Success!", f"Audiobook saved successfully at:\n{output_file}")

    except subprocess.CalledProcessError as e:
        messagebox.showerror("FFmpeg Error", f"There was an issue converting:\n{e}")
    except Exception as e:
        messagebox.showerror("Error", f"An unexpected error occurred:\n{e}")
    finally:
        # 5. Clean up and restore button
        if os.path.exists(temp_list):
            os.remove(temp_list)
        btn.config(text="Select files and Merge", state=tk.NORMAL)

# --- Graphical Interface ---
root = tk.Tk()
root.title("Audiobook Converter")
root.geometry("380x150")
root.eval('tk::PlaceWindow . center') # Center on screen

label = tk.Label(root, text="Convert multiple MP3/M4B into a single M4B file", pady=15)
label.pack()

btn = tk.Button(root, text="Select files and Merge", command=merge_audios, pady=5)
btn.pack()

root.mainloop()