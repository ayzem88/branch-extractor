import re
import os
import tkinter as tk
from tkinter import filedialog
import tkinter.messagebox
import customtkinter

def find_words_with_sequence(file_path, root):
    allowed_letters = r"[أإءئآؤسلتمونيهاةكًٌٍَُِّْ]" 
    hamza_variations = ['ء', 'أ', 'إ', 'آ', 'ؤ', 'ئ']  
    wawi_variations = ['و', 'ي', 'ا']
    
    def letter_pattern(letter):
        if letter == 'ء':
            return '.*[ءأإآؤئ]'
        elif letter == 'و' or letter == 'ي':
            return '.*[ويا]'
        else:
            return f'.*{letter}'
    
    root_letters = [letter_pattern(letter) for letter in root]
    pattern = f'{"".join(root_letters)}.*'
    allowed_chars = set(root + allowed_letters)
    
    if 'ء' in root:
        allowed_chars.update(hamza_variations)
    if 'و' in root or 'ي' in root:
        allowed_chars.update(wawi_variations)
    
    line_counts = {}
    
    with open(file_path, 'r', encoding='utf-8') as file:
        lines = file.readlines()
        for line in lines:
            words = line.split()
            for word in words:
                cleaned_word = re.sub("[ًٌٍَُِّْ]", "", word)
                if re.search(pattern, cleaned_word) and set(cleaned_word).issubset(allowed_chars):
                    line_text = line.strip()
                    line_counts[line_text] = line_counts.get(line_text, 0) + 1
    
    sorted_lines = sorted(line_counts.items(), key=lambda item: item[1], reverse=True)
    output_file_path = f"{root}.txt"
    
    with open(output_file_path, 'w', encoding='utf-8') as output_file:
        for line, count in sorted_lines:
            output_file.write(f"{line} - {count}\n")
    
    os.startfile(output_file_path)

def browse_file():
    file_path = filedialog.askopenfilename()
    file_path_label.configure(text=file_path)
    return file_path

def execute():
    file_path = file_path_label.cget("text")
    root = root_entry.get()
    find_words_with_sequence(file_path, root)

customtkinter.set_appearance_mode("Dark")
customtkinter.set_default_color_theme("blue")

window = customtkinter.CTk()
window.title("0.1 المختار الاشتقاقيّ")
window.geometry("680x580")

browse_button = customtkinter.CTkButton(window, text="المدونة", command=browse_file, fg_color="transparent", border_width=2, text_color=("gray60", "#DCE4EE"))
browse_button.pack()

file_path_label = customtkinter.CTkLabel(window, text="", fg_color="transparent")
file_path_label.pack()

root_entry = customtkinter.CTkEntry(window, fg_color="transparent")
root_entry.pack()
root_entry.insert(0, "")

execute_button = customtkinter.CTkButton(window, text="بحث", command=execute, fg_color="transparent", border_width=2, text_color=("gray10", "#DCE4EE"))
execute_button.pack()

window.mainloop()
