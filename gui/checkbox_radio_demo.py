import tkinter as tk
from tkinter import StringVar
from tkinter.scrolledtext import ScrolledText

def show_selection():
    # แสดงการเลือกใน ScrolledText
    text_area.delete("1.0", tk.END)  # ลบข้อความเก่า
    text_area.insert(tk.END, f"CheckBox: {'Selected' if var_checkbox.get() else 'Not Selected'}\n")
    text_area.insert(tk.END, f"RadioButton: {var_radiobutton.get()}\n")

def clear_selection():
    # ล้าง CheckBox และ RadioButton
    var_checkbox.set(False)  # ล้าง CheckBox
    var_radiobutton.set("Option 1")  # รีเซ็ต RadioButton ไปยัง Option 1
    text_area.delete("1.0", tk.END)  # ลบข้อความเก่าใน ScrolledText
    text_area.insert(tk.END, "0\n")  # แสดงค่า 0 ใน ScrolledText

root = tk.Tk()

# สร้าง ScrolledText
text_area = ScrolledText(root, width=40, height=10)
text_area.pack()

# ตัวแปรสำหรับ CheckBox
var_checkbox = tk.BooleanVar()

# สร้าง CheckBox
checkbox = tk.Checkbutton(root, text="CheckBox", variable=var_checkbox, command=show_selection)
checkbox.pack()

# ตัวแปรสำหรับ RadioButton
var_radiobutton = StringVar(value="Option 1")

# สร้าง RadioButton
radiobutton1 = tk.Radiobutton(root, text="Option 1", variable=var_radiobutton, value="Option 1", command=show_selection)
radiobutton1.pack()

radiobutton2 = tk.Radiobutton(root, text="Option 2", variable=var_radiobutton, value="Option 2", command=show_selection)
radiobutton2.pack()

# ปุ่มสำหรับล้าง CheckBox และ RadioButton
clear_button = tk.Button(root, text="ล้างการเลือก", command=clear_selection)
clear_button.pack()

root.mainloop()