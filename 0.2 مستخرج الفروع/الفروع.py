import re
import os
import sys  # تم إضافة استيراد مكتبة sys
import tkinter as tk
from tkinter import filedialog
import tkinter.messagebox
import customtkinter

def find_words_with_sequence(directory_path, root, excluded_letters, min_length, max_length):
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

    word_counts = {}

    # قراءة كل الملفات النصية داخل المجلد
    for filename in os.listdir(directory_path):
        if filename.endswith(".txt"):  # قراءة فقط الملفات النصية
            file_path = os.path.join(directory_path, filename)
            with open(file_path, 'r', encoding='utf-8') as file:
                words = file.read().split()
                for word in words:
                    cleaned_word = re.sub("[ًٌٍَُِّْ]", "", word)
                    # استثناء الكلمات التي تحتوي على الحروف المستثناة
                    if any(letter in cleaned_word for letter in excluded_letters):
                        continue
                    # التحقق من طول الكلمة
                    word_length = len(cleaned_word)
                    if word_length < min_length or word_length > max_length:
                        continue
                    if re.search(pattern, cleaned_word) and set(cleaned_word).issubset(allowed_chars):
                        word_counts[word] = word_counts.get(word, 0) + 1

    # فرز الكلمات حسب التكرار
    sorted_words = sorted(word_counts.items(), key=lambda item: item[1], reverse=True)
    
    # كتابة النتائج في ملف جديد
    output_file_path = os.path.join(directory_path, f"{root}.txt")
    with open(output_file_path, 'w', encoding='utf-8') as output_file:
        for word, count in sorted_words:
            output_file.write(f"{word} - {count}\n")

    os.startfile(output_file_path)

def browse_folder():
    directory_path = filedialog.askdirectory()  # فتح مستعرض لتحديد المجلد
    file_path_label.configure(text=directory_path)
    return directory_path

def execute():
    directory_path = file_path_label.cget("text")
    root = root_entry.get()
    excluded_letters = excluded_entry.get()  # الحصول على الحروف المستثناة
    length_range = length_entry.get()  # الحصول على مدى أطوال الكلمات

    # التحقق من أن المجلد والمسارات والجذر ليست فارغة
    if not directory_path or not root:
        tkinter.messagebox.showwarning("تحذير", "يرجى تحديد المجلد وإدخال الجذر.")
        return

    # معالجة مدى الأطوال المدخل
    min_length = max_length = None
    try:
        if '-' in length_range:
            parts = length_range.split('-')
            min_length = int(parts[0].strip())
            max_length = int(parts[1].strip())
        elif length_range.strip():
            min_length = max_length = int(length_range.strip())
        else:
            min_length = 3  # قيمة افتراضية إذا لم يتم إدخال مدى
            max_length = 20
    except ValueError:
        tkinter.messagebox.showerror("خطأ", "يرجى إدخال مدى أطوال صحيح (مثال: 3-7).")
        return

    find_words_with_sequence(directory_path, root, excluded_letters, min_length, max_length)

# إعدادات الخط الافتراضي
custom_font = ("PT Bold Heading", 14)

# تفعيل وضع المظهر الداكن
customtkinter.set_appearance_mode("Dark")
customtkinter.set_default_color_theme("blue")  # يمكنك تخصيص السمة حسب الرغبة

# إنشاء النافذة الرئيسية
window = customtkinter.CTk()
window.title("نسخة تجريبيّة")
window.geometry("700x500")
window.resizable(False, False)

# تعيين خلفية رمادية داكنة ثابتة
window.configure(bg="#2E2E2E")  # رمادي داكن

# إضافة عنوان مخصص في الداخل
title_label = customtkinter.CTkLabel(
    window,
    text= "مستخرج الفروع",
    font=("PT Bold Heading", 18),
    text_color="#FFFFFF",  # أبيض
    bg_color="#2E2E2E"  # نفس لون الخلفية
)
title_label.pack(pady=10)

# إنشاء إطار رئيسي لوضع المكونات داخله
main_frame = customtkinter.CTkFrame(window, bg_color="#2E2E2E", fg_color="#2E2E2E")
main_frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

# تعريف الألوان المخصصة
button_fg_color = "#4B4B4B"       # رمادي متوسط للأزرار
button_hover_color = "#5A5A5A"    # رمادي فاتح لتأثير التمرير
entry_bg_color = "#4B4B4B"        # رمادي متوسط لمربعات الإدخال
entry_border_color = "#6C7A89"    # تدرج لوني 1
label_text_color = "#FFFFFF"      # أبيض

# زر اختيار المجلد
browse_button = customtkinter.CTkButton(
    main_frame, 
    text="اختيار المجلد", 
    command=browse_folder, 
    font=custom_font,
    fg_color=button_fg_color,
    hover_color=button_hover_color,
    corner_radius=8,
    text_color=label_text_color
)
browse_button.grid(row=0, column=0, columnspan=2, pady=(0, 10), padx=20, sticky="ew")

# عرض مسار المجلد المحدد
file_path_label = customtkinter.CTkLabel(
    main_frame, 
    text="", 
    font=custom_font,
    fg_color="transparent",
    text_color=label_text_color,
    wraplength=650,
    justify="center",
    bg_color="transparent"
)
file_path_label.grid(row=1, column=0, columnspan=2, pady=(0, 20), padx=20)

# مربع إدخال الجذر بدون تسمية، مع تمركز النص
root_entry = customtkinter.CTkEntry(
    main_frame, 
    font=custom_font,
    placeholder_text="أدخل الجذر هنا",
    width=300,
    corner_radius=8,
    fg_color=entry_bg_color,
    text_color=label_text_color,
    border_color=entry_border_color,
    border_width=1,
    justify="center"  # تمركز النص داخل الخانة
)
root_entry.grid(row=2, column=0, columnspan=2, pady=5, padx=20, sticky="ew")

# مربع لإدخال الحروف المستثناة بدون تسمية، مع تمركز النص
excluded_entry = customtkinter.CTkEntry(
    main_frame, 
    font=custom_font,
    placeholder_text="الحروف المستثناة (اختياري)",
    width=300,
    corner_radius=8,
    fg_color=entry_bg_color,
    text_color=label_text_color,
    border_color=entry_border_color,
    border_width=1,
    justify="center"  # تمركز النص داخل الخانة
)
excluded_entry.grid(row=3, column=0, columnspan=2, pady=5, padx=20, sticky="ew")

# مربع إدخال مدى أطوال الكلمات
length_entry = customtkinter.CTkEntry(
    main_frame,
    font=custom_font,
    placeholder_text="أطوال الكلمات (مثال: 3-7)",
    width=300,
    corner_radius=8,
    fg_color=entry_bg_color,
    text_color=label_text_color,
    border_color=entry_border_color,
    border_width=1,
    justify="center"  # تمركز النص داخل الخانة
)
length_entry.grid(row=4, column=0, columnspan=2, pady=5, padx=20, sticky="ew")

# زر البحث
execute_button = customtkinter.CTkButton(
    main_frame, 
    text="بحث", 
    command=execute, 
    font=custom_font,
    fg_color=button_fg_color,
    hover_color=button_hover_color,
    corner_radius=8,
    text_color=label_text_color
)
execute_button.grid(row=5, column=0, columnspan=2, pady=30, padx=20, sticky="ew")

# إضافة فوتر بنفس لون الخلفية الرمادي الداكن
footer = customtkinter.CTkLabel(
    window,
    text="© 2024 جميع الحقوق محفوظة",
    font=("PT Bold Heading", 12),
    text_color=label_text_color,
    bg_color="#2E2E2E"
)
footer.pack(side="bottom", pady=10)

window.mainloop()
