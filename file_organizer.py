import shutil
from pathlib import Path
import tkinter as tk
from tkinter import filedialog, messagebox


def organize_folder(folder_path: Path):
    file_types = {
    'Documents' : ['.pdf', '.docx', '.txt'],
    'Images' : ['.jpg', '.jpeg', '.png'],
    'Data' : ['.csv', '.xlsx'],
    'Code' : ['.js', '.c', '.cpp', '.html', '.css'],
    'Archives' : ['.zip', '.rar', '.tar']
    }

    for folder in file_types.keys():
        (folder_path / folder).mkdir(exist_ok=True)

    files = [f for f in folder_path.iterdir() if f.is_file()]    

    moved = 0
    for file in files:
        if not file.exists() or file.suffix == '.py':
            continue

        ext = file.suffix.lower()
        
        for category, extensions in file_types.items():
            if ext in extensions:
                destination = folder_path / category / file.name
                shutil.move(str(file), str(destination))
                moved += 1
                break

    return moved        

def choose_folder():
    path = filedialog.askdirectory(title='Select Folder to Organize')
    if not path:
        return
    folder_path = Path(path)
    moved = organize_folder(folder_path)
    messagebox.showinfo('Done', f"🎉 organized {moved} files in:\n{folder_path}")

root = tk.Tk()
root.title("Folder Organizer")
root.geometry('350x200')

title_label = tk.Label(root, text='📁 Folder Organizer', font = ('Arial', 16))
title_label.pack(pady=20)

choose_btn = tk.Button(root, text='Choose Folder', command=choose_folder, width=20, height=2, bg='#4CAF50', fg='white')
choose_btn.pack(pady=10)

exit_btn = tk.Button(root, text='Exit', command=root.quit, width=20, height=2)
exit_btn.pack(pady=5)

root.mainloop()