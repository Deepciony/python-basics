import tkinter as tk
from tkinter import *
from tkinter import ttk,messagebox

course_id = ['01355101','01355102','01417111','01418111','01418112','01418141','01999021','01999111','02999144']
course_details = {'01355101': ('English for Everyday Life',3),
                  '01355102': ('English for University Life',3),
                  '01417111': ('Calculus I',3),
                  '01418111': ('Introduction to Computer Science',3),
                  '01418112': ('Fundamental Programming Concepts',3),
                  '01418141': ('Intellectual Properties and Professional Ethics',3),
                  '01999021': ('Thai Language for Communication',3),
                  '01999111': ('Knowledge of the Land',2),
                  '02999144': ('Life Skill for Undergraduate Student',1)}
selected_grade = (('A', 4.0), ('B+', 3.5), ('B', 3.0), ('C+', 2.5), ('C', 2.0), 
          ('D+', 1.5), ('D', 1.0), ('F', 0.0), ('P', -1),('NP',-2), ('W',-3))

added_course = [] # เก็บวิชาที่บันทึกแล้ว
added_credit = [] # เก็บ Credit ของแต่ละวิชา
added_grade = [] # เก็บเกรดของแต่ละวิชา


# ********************รวม Function ทำงาน**************************
def cal():
    if not added_credit:  # ตรวจสอบว่ามีหน่วยกิตหรือไม่
        lbl_Credits.config(text="จำนวนหน่วยกิต: \n0")
        lbl_GPA.config(text="ผลการเรียน: \n0.00")
        return  # ถ้าไม่มีข้อมูลให้กลับออกไป
    
    # P, NP and W carry negative codes and do not count toward the GPA
    graded = [(c, g) for c, g in zip(added_credit, added_grade) if g >= 0]
    sum_credits = sum(c for c, g in graded)
    sum_grades = sum(c * g for c, g in graded)
    # คำนวณ GPA
    GPA = sum_grades / sum_credits if sum_credits >0 else 0

    # แสดงผลออก Label
    lbl_Credits.config(text= "จำนวนหน่วยกิต: \n" + str(sum_credits))
    lbl_GPA.config(text="ผลการเรียน: \n" + str('{:.2f}'.format(GPA)))
    

def click(action, root, table , et_credit, et_name, cbo_id, r):
    
    if action =='add' :
        # อ่านค่าจาก Widget
        course_id = cbo_id.get()
        course_name = et_name.get()
        credits = et_credit.get()
        grade = r.get()
        # id
        if course_id == "":
            messagebox.showinfo(title='Error', message="กรุณาเลือกวิชาที่ต้องการเพิ่มในตาราง")
            return
        # name
        # credit
        # grade
        elif course_name == "" or credits == "" or grade == "":
            messagebox.showinfo(title='Error', message="กรุณากรอกข้อมูลให้ครบถ้วน")
            return
        
        # ตรวจสอบความครบถ้วนของข้อมูล
        if course_id == "" and course_name ==  "" and grade == "" and credits == "":
            messagebox.showerror("error","ข้อมูลไม่ครบ")
            return
        
        # ตรวจสอบวิชาซ้ำ
        elif  course_id in added_course :
            messagebox.showerror("error","วิชาซ้ำ")
            return
        else:
            # เอาค่าใส่ Tree -- grade,credit ต้องเป็นตัวเลข
            table.insert('', 'end', values=(course_id, course_name, credits , grade))
            # เอาค่าใส่ List เพื่อเก็บข้อมูลวิชาที่ลงทะเบียนแล้ว
             # เอาค่าใส่ List
            added_course.append(course_id)
            added_credit.append(int(credits))
            added_grade.append(float(grade))
            #คำนวณ+แสดงผล 
            cal()
            

    if action=='delete':
            # ลบออกจาก Tree
            for selected_item in table.selection():
                item =table.item(selected_item)
                record = item['values']
                id = '0'+str (record[0])
                idx = added_course.index(id)
                if idx >= 0:
                    answer = messagebox.askyesno(title='ยืนยันการลบ',message = 'คุณต้องการลบรายการนี้หรือไม่?')
            # นำออกจาก List
                    if answer:
                        added_course.pop(idx)
                        added_credit.pop(idx)
                        added_grade.pop(idx)
                        table.delete(selected_item)
                #คำนวณ+แสดงผล
                        cal()
    if action=='close':
        root.destroy()
        
# *********************************************************************


def id_changed(e):
    id=varId.get()
    # อ่านค่าเอา id ไปหาใน Dictionary 
    name=course_details[id][0]
    credit=course_details[id][1]
    # ชื่อใส่ใน Entry name / หน่วยกิต ใส่ใน Entry name
    varName.set(name)
    varCredit.set(credit)

# ******************** รวม Widget
def create_input():
    ttk.Label(root,text='รหัสวิชา').place(x=10,y=10)
    ttk.Label(root,text='ชื่อวิชา').place(x=10,y=40)
    ttk.Label(root,text='หน่วยกิต').place(x=10,y=70)
    ttk.Label(root,text='ผลการเรียน').place(x=10,y=100)

    # ---------Combobox
    cbo_id=ttk.Combobox(root,textvariable=varId)
    cbo_id.place(x=80,y=10)
    cbo_id['values']=course_id
    
    # 1.เมื่อ Combobox ถูกเลือกให้เรียก Function id_changed
    cbo_id.bind('<<ComboboxSelected>>', id_changed)  # bind the selected value change

    # ผูกค่ากับ varName
    et_name=ttk.Entry(root,textvariable=varName,width=40)
    et_name.place(x=80,y=40)

    # ผูกกับ varCredit
    et_credit=ttk.Entry(root,textvariable=varCredit,width=3)
    et_credit.place(x=80,y=70)

    # --------- Radio
    # Loop สร้าง radio 5xความยาวของ tuble grade
    #เอาไว้นับว่าครบ 5 หรือยัง
    i=0 
    # กำหนดจุดเริ่มต้น x,y
    xpos=80
    ypos=100
    for grade in selected_grade:
        i+=1 
        # อ่านค่าจาก Tuple ได้ Tupleมามีสองค่า index0 แสดงText index1 แสดงValue
        r=ttk.Radiobutton(root,text=grade[0],value=grade[1],variable=varGrade)
        r.place(x=xpos,y=ypos)
        if i%6 != 0:
            # ตำแหน่งที่หาร 6 ไม่ลงตัว(เริ่มจาก1)ก็วาง
            r.place(x=xpos,y=ypos)
            # เพิ่ม index x
            xpos=xpos+60
        else:
            # ถ้าหาร 6 ลงตัว(คือเป็นตัวที่6) ก็ขึ้นบรรทัดใหม่
            xpos=80
            ypos=ypos+30
            # แล้ววาง widget
            r.place(x=xpos,y=ypos)
            # เป็นการวางตำแหน่งที่1 แต่เศษเป็น 0 ก็ต้องเพิ่มindex ไปอีก1
            # เพิ่ม index x
            i+=1
            xpos=xpos+60

    # ---------Button Label
    btn_add = ttk.Button(root, text='Add',width=20,command=lambda: click('add', root , table,et_credit , et_name, cbo_id ,varGrade))
    btn_add.place(x=350,y=10)
    btn_delete =ttk.Button(root, text='Delete',width=20,command=lambda: click('delete',root ,table, et_credit , et_name, cbo_id ,varGrade))
    btn_delete.place(x=350,y=40)
    btn_close = ttk.Button(root, text='Close',width=20,command=lambda: click('close',root ,table, et_credit , et_name, cbo_id ,varGrade))
    btn_close.place(x=350,y=70)

def create_table():
    # --------Treeview
    # กำหนดคอลัมน์ของตาราง
    columns = ('course_id', 'course_name', 'credit', 'grade')
    tree = ttk.Treeview(root, columns=columns, show='headings')

    # สร้างหัวข้อคอลัมน์ของตาราง
    tree.heading('course_id', text='รหัสวิชา')
    tree.heading('course_name', text='ชื่อวิชา')
    tree.heading('credit', text='หน่วยกิต')
    tree.heading('grade', text='ผลการเรียน')

    # กำหนดความกว้างของคอลัมน์
    tree.column("course_id", minwidth=0, width=60, stretch=NO)
    tree.column("course_name", minwidth=0, width=160, stretch=NO)
    tree.column("credit", minwidth=0, width=50, stretch=NO)
    tree.column("grade", minwidth=0, width=60, stretch=NO)
    return tree

# MAIN
root = tk.Tk()
root.title("GPA")
root.geometry('500x500+400+100')

# สร้าง Widget Variable สำหรับติดต่อกับ Widget
varName=tk.StringVar()
varId=tk.StringVar()
varCredit=tk.StringVar()
varGrade=tk.StringVar()

# สร้าง Input
create_input()
# สร้าง Table ที่ต้องสร้างแยกเพราะต้องเอา Table ไว้ที่ Main ให้ Fuction อื่นมากำหนดค่าได้
table=create_table()
table.place(x=10,y=200)

# สร้าง Label
sum_credits=0
GPA=0
lbl_Credits=tk.Label(text=f'\n   จำนวนหน่วยกิต = {sum_credits}\n',width=20,background='orchid1',foreground='black')
lbl_Credits.place(x=350,y=200)
lbl_GPA=tk.Label(text=f'\n   GPA = {GPA:,.2f}\n',width=20,background='cyan2',foreground='black')
lbl_GPA.place(x=350,y=260)

root.mainloop()
