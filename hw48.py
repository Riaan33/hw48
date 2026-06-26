
import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
from googletrans import Translator, LANGUAGES

root = tk.Tk()
root.title("Language Translator")
root.geometry("850x500")
root.configure(bg="#f0f2f5")  # Soft background color
root.resizable(False, False)

title_label = tk.Label( root,text="Language Translator",font=("Arial", 24, "bold italic"),bg="#f0f2f5",fg="#333333",)
title_label.pack(pady=20)

language_list = [name.title() for name in LANGUAGES.values()]
language_list.sort()

src_language_list = ["Auto-Detect"] + language_list

main_frame = tk.Frame(root, bg="#f0f2f5")
main_frame.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)

left_frame = tk.Frame(main_frame, bg="#f0f2f5")
left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10)

right_frame = tk.Frame(main_frame, bg="#f0f2f5")
right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=10)


input_label = tk.Label(left_frame, text="Enter Text", font=("Arial", 12, "bold"), bg="#f0f2f5")
input_label.pack(anchor="w", pady=(0, 5))

src_lang_combobox = ttk.Combobox(left_frame, values=src_language_list, state="readonly", font=("Arial", 10))
src_lang_combobox.pack(fill=tk.X, pady=(0, 10))
src_lang_combobox.set("English")

output_label = tk.Label(right_frame, text="Output", font=("Arial", 12, "bold"), bg="#f0f2f5")
output_label.pack(anchor="w", pady=(0, 5))

dest_lang_combobox = ttk.Combobox(
    right_frame, values=language_list, state="readonly", font=("Arial", 10))
dest_lang_combobox.pack(fill=tk.X, pady=(0, 10))
dest_lang_combobox.set("Choose output language")  

left_text = tk.Text(left_frame, wrap=tk.WORD, font=("Arial", 12), bg="#ffffff",relief=tk.SOLID,bd=1,)
left_text.pack


right_text = tk.Text(right_frame,wrap=tk.WORD,font=("Arial", 12),bg="#f9f9f9",relief=tk.SOLID,bd=1,)
right_text.pack

translate_btn = tk.Button(root,text="Translate",font=("Arial", 14, "bold"),bg="#1a73e8",fg="#ffffff",activebackground="#f5f6f8",activeforeground="#ffffff",relief=tk.FLAT,command=translate_text)
translate_btn.pack(pady=20, ipady=5, ipadx=20)

root.mainloop()