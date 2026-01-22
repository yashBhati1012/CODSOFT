import tkinter as tk
from tkinter import messagebox
import json
import os

class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("To-Do List")
        self.root.geometry("450x550")
        self.filename = "tasks_data.json"

        
        self.root.configure(bg="#f0f0f0")
        tk.Label(root, text="Task Manager", font=("Arial", 18, "bold"), bg="#f0f0f0").pack(pady=10)

        self.task_entry = tk.Entry(root, font=("Arial", 12), width=30)
        self.task_entry.pack(pady=5)

        
        btn_frame = tk.Frame(root, bg="#f0f0f0")
        btn_frame.pack(pady=5)
        
        tk.Button(btn_frame, text="Add", command=self.add_task, bg="#000000", fg="white", width=10).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="Save Now", command=self.save_tasks, bg="#000000", fg="white", width=10).grid(row=0, column=1, padx=5)

        self.tasks_listbox = tk.Listbox(root, font=("Arial", 12), width=45, height=10)
        self.tasks_listbox.pack(pady=10, padx=20)

       
        act_frame = tk.Frame(root, bg="#f0f0f0")
        act_frame.pack()
        tk.Button(act_frame, text="✔ Done", command=lambda: self.update_status("[DONE]", "green")).grid(row=0, column=0, padx=2)
        tk.Button(act_frame, text="✖ Cancel", command=lambda: self.update_status("[CANCELED]", "red")).grid(row=0, column=1, padx=2)
        tk.Button(act_frame, text="🗑 Delete", command=self.delete_task).grid(row=0, column=2, padx=2)

        
        self.load_tasks()

    def add_task(self):
        task = self.task_entry.get()
        if task:
            self.tasks_listbox.insert(tk.END, f"[ ] {task}")
            self.task_entry.delete(0, tk.END)
            self.save_tasks() # Auto-save
        else:
            messagebox.showwarning("Empty", "Enter a task first!")

    def update_status(self, prefix, color):
        try:
            idx = self.tasks_listbox.curselection()[0]
            current_text = self.tasks_listbox.get(idx)
            clean = current_text.split("] ")[-1]
            self.tasks_listbox.delete(idx)
            self.tasks_listbox.insert(idx, f"{prefix} {clean}")
            self.tasks_listbox.itemconfig(idx, fg=color)
            self.save_tasks()
        except: pass

    def delete_task(self):
        try:
            idx = self.tasks_listbox.curselection()[0]
            self.tasks_listbox.delete(idx)
            self.save_tasks()
        except: pass


    def save_tasks(self):
        tasks = self.tasks_listbox.get(0, tk.END)
        with open(self.filename, "w") as f:
            json.dump(tasks, f)

    def load_tasks(self):
        if os.path.exists(self.filename):
            with open(self.filename, "r") as f:
                tasks = json.load(f)
                for task in tasks:
                    self.tasks_listbox.insert(tk.END, task)
                    if "[DONE]" in task: self.tasks_listbox.itemconfig(tk.END, fg="green")
                    if "[CANCELED]" in task: self.tasks_listbox.itemconfig(tk.END, fg="red")

if __name__ == "__main__":
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()