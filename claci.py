import tkinter as tk
def press(v):
    entry.insert(tk.END, v)
def clear():
    entry.delete(0, tk.END)
def cal():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(tk.END, str(result))
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")
root = tk.Tk()
root.title("Calculator")
root.configure(bg="#1e1e1e")
root.resizable(False, False)
entry = tk.Entry(root, font=("Segoe UI", 20), bg="#2d2d2d",fg="white",bd=0, justify="right")
entry.grid(row=0, column=0, columnspan=4, padx=12, pady=12, ipady=10)
buttons = [
    '7', '8', '9', '/',
    '4', '5', '6', '*',
    '1', '2', '3', '-',
    '0', '.', '=', '+',
]

r=1
c=0
for b in buttons:
    cmd=cal if b=='=' else lambda x=b: press(x)
    tk.Button(root,text=b,command=cmd,font=("Segoe UI",14),bg="#ff9500",fg="white",bd=0, width=5, height=2).grid(row=r,column=c,padx=5,pady=5)
    c+=1
    if c==4:
        c=0
        r+=1
tk.Button(root,text='C',command=clear,font=("Segoe UI",14),bg="#ff3b3b",fg="white",bd=0, width=22, height=2).grid(row=r,column=0,columnspan=4,pady=8)
root.mainloop()