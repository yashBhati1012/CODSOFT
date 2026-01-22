import tkinter as tk, pandas as pd, os
from tkinter import messagebox

class ContactBook:
    def __init__(self, root):
        self.root, self.file = root, "contacts.xlsx"
        self.root.title("Excel Contact Manager")
        self.root.geometry("500x600")
        
        # Load or Create Excel Data
        if os.path.exists(self.file):
            self.df = pd.read_excel(self.file)
        else:
            self.df = pd.DataFrame(columns=["Name", "Phone", "Email", "Pincode", "City", "Country"])

        # Input Fields
        self.fields = ["Name", "Phone", "Email", "Pincode", "City", "Country"]
        self.entries = {}
        
        for f in self.fields:
            row = tk.Frame(root)
            row.pack(fill='x', padx=20, pady=2)
            tk.Label(row, text=f, width=10, anchor='w').pack(side='left')
            self.entries[f] = tk.Entry(row)
            self.entries[f].pack(side='right', expand=True, fill='x')

        # Buttons
        btn_f = tk.Frame(root)
        btn_f.pack(pady=10)
        tk.Button(btn_f, text="Add/Update", bg="#4caf50", fg="white", command=self.save).pack(side='left', padx=5)
        tk.Button(btn_f, text="Delete", bg="#f44336", fg="white", command=self.delete).pack(side='left', padx=5)
        tk.Button(btn_f, text="Clear", command=self.clear).pack(side='left', padx=5)

        # Listbox to show contacts
        tk.Label(root, text="Select a contact to Edit/Delete:", font=("Arial", 10, "bold")).pack()
        self.list = tk.Listbox(root, height=10)
        self.list.pack(fill='both', padx=20, pady=10)
        self.list.bind('<<ListboxSelect>>', self.load_entry)
        
        self.refresh_list()

    def refresh_list(self):
        self.list.delete(0, 'end')
        for n in self.df['Name']: self.list.insert('end', n)

    def save(self):
        data = {f: self.entries[f].get() for f in self.fields}
        if not data["Name"]: return messagebox.showwarning("Error", "Name is required")
        
        # If name exists, update it; otherwise, add new
        self.df = self.df[self.df['Name'] != data["Name"]]
        self.df = pd.concat([self.df, pd.DataFrame([data])], ignore_index=True)
        self.df.to_excel(self.file, index=False)
        self.refresh_list()
        self.clear()
        messagebox.showinfo("Success", "Contact Saved to Excel")

    def load_entry(self, _):
        if not self.list.curselection(): return
        name = self.list.get(self.list.curselection())
        row = self.df[self.df['Name'] == name].iloc[0]
        for f in self.fields:
            self.entries[f].delete(0, 'end')
            self.entries[f].insert(0, row[f])

    def delete(self):
        name = self.entries["Name"].get()
        self.df = self.df[self.df['Name'] != name]
        self.df.to_excel(self.file, index=False)
        self.refresh_list()
        self.clear()

    def clear(self):
        for e in self.entries.values(): e.delete(0, 'end')

root = tk.Tk()
ContactBook(root)
root.mainloop()