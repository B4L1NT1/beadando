import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
from budget_HB import Finance_HB, sum_balance_HB

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Budget Tracker Application")
        self.root.geometry("1000x750")
        
        self.finance_manager = Finance_HB()
        self.selected_transaction_id = None
        
        self.setup_ui()
        self.update_display()
        self.refresh_transaction_list()
    
    def setup_ui(self):
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(0, weight=1)
        
        ttk.Label(main_frame, text="Budget Tracker", font=("Arial", 16, "bold")).grid(row=0, column=0, pady=10)
        
        self.notebook = ttk.Notebook(main_frame)
        self.notebook.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=10)
        main_frame.rowconfigure(1, weight=1)
        
        self.setup_add_tab()
        self.setup_edit_tab()
    
    def setup_add_tab(self):
        add_tab = ttk.Frame(self.notebook, padding="10")
        self.notebook.add(add_tab, text="Add Transaction")
        
        add_tab.columnconfigure(0, weight=1)
        
        input_frame = ttk.LabelFrame(add_tab, text="Add Transaction", padding="10")
        input_frame.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=10)
        
        ttk.Label(input_frame, text="Type:").grid(row=0, column=0, padx=5, pady=5)
        self.transaction_type = tk.StringVar(value="income")
        type_frame = ttk.Frame(input_frame)
        type_frame.grid(row=0, column=1, padx=5, pady=5)
        ttk.Radiobutton(type_frame, text="Income", variable=self.transaction_type, value="income").pack(side=tk.LEFT, padx=5)
        ttk.Radiobutton(type_frame, text="Expense", variable=self.transaction_type, value="expense").pack(side=tk.LEFT, padx=5)
        
        ttk.Label(input_frame, text="Amount:").grid(row=1, column=0, padx=5, pady=5)
        self.amount_entry = ttk.Entry(input_frame, width=20)
        self.amount_entry.grid(row=1, column=1, padx=5, pady=5)
        
        ttk.Label(input_frame, text="Description:").grid(row=2, column=0, padx=5, pady=5)
        self.description_entry = ttk.Entry(input_frame, width=20)
        self.description_entry.grid(row=2, column=1, padx=5, pady=5)
        
        add_button = ttk.Button(input_frame, text="Add Transaction", command=self.add_transaction)
        add_button.grid(row=3, column=0, columnspan=2, pady=10)
        
        balance_frame = ttk.LabelFrame(add_tab, text="Balance", padding="10")
        balance_frame.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=10)
        
        self.balance_label = ttk.Label(balance_frame, text="Current Balance: $0.00", font=("Arial", 14, "bold"))
        self.balance_label.grid(row=0, column=0)
        
        chart_frame = ttk.LabelFrame(add_tab, text="Transaction Chart", padding="10")
        chart_frame.grid(row=2, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=10)
        add_tab.rowconfigure(2, weight=1)
        chart_frame.columnconfigure(0, weight=1)
        chart_frame.rowconfigure(0, weight=1)
        
        self.fig = Figure(figsize=(8, 4), dpi=100)
        self.ax = self.fig.add_subplot(111)
        self.canvas = FigureCanvasTkAgg(self.fig, chart_frame)
        self.canvas.get_tk_widget().grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        self.amount_entry.bind('<Return>', lambda e: self.add_transaction())
        self.description_entry.bind('<Return>', lambda e: self.add_transaction())
    
    def setup_edit_tab(self):
        edit_tab = ttk.Frame(self.notebook, padding="10")
        self.notebook.add(edit_tab, text="Edit Transactions")
        
        edit_tab.columnconfigure(0, weight=1)
        edit_tab.rowconfigure(0, weight=1)
        
        list_frame = ttk.LabelFrame(edit_tab, text="Transactions", padding="10")
        list_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=10)
        list_frame.columnconfigure(0, weight=1)
        list_frame.rowconfigure(0, weight=1)
        
        columns = ('ID', 'Type', 'Amount', 'Description', 'Date')
        self.tree = ttk.Treeview(list_frame, columns=columns, show='headings', height=15)
        
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=150, anchor='center')
        
        self.tree.column('ID', width=50)
        self.tree.column('Description', width=200)
        self.tree.column('Date', width=180)
        
        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        self.tree.bind('<<TreeviewSelect>>', self.on_select)
        
        edit_frame = ttk.LabelFrame(edit_tab, text="Edit Selected Transaction", padding="10")
        edit_frame.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=10)
        
        ttk.Label(edit_frame, text="Type:").grid(row=0, column=0, padx=5, pady=5)
        self.edit_transaction_type = tk.StringVar(value="income")
        edit_type_frame = ttk.Frame(edit_frame)
        edit_type_frame.grid(row=0, column=1, padx=5, pady=5)
        ttk.Radiobutton(edit_type_frame, text="Income", variable=self.edit_transaction_type, value="income").pack(side=tk.LEFT, padx=5)
        ttk.Radiobutton(edit_type_frame, text="Expense", variable=self.edit_transaction_type, value="expense").pack(side=tk.LEFT, padx=5)
        
        ttk.Label(edit_frame, text="Amount:").grid(row=1, column=0, padx=5, pady=5)
        self.edit_amount_entry = ttk.Entry(edit_frame, width=20)
        self.edit_amount_entry.grid(row=1, column=1, padx=5, pady=5)
        
        ttk.Label(edit_frame, text="Description:").grid(row=2, column=0, padx=5, pady=5)
        self.edit_description_entry = ttk.Entry(edit_frame, width=20)
        self.edit_description_entry.grid(row=2, column=1, padx=5, pady=5)
        
        button_frame = ttk.Frame(edit_frame)
        button_frame.grid(row=3, column=0, columnspan=2, pady=10)
        
        update_button = ttk.Button(button_frame, text="Update Transaction", command=self.update_transaction)
        update_button.pack(side=tk.LEFT, padx=5)
        
        delete_button = ttk.Button(button_frame, text="Delete Transaction", command=self.delete_transaction)
        delete_button.pack(side=tk.LEFT, padx=5)
        
        refresh_button = ttk.Button(button_frame, text="Refresh List", command=self.refresh_transaction_list)
        refresh_button.pack(side=tk.LEFT, padx=5)
    
    def add_transaction(self):
        try:
            amount = float(self.amount_entry.get())
            description = self.description_entry.get().strip()
            transaction_type = self.transaction_type.get()
            
            if amount <= 0:
                messagebox.showerror("Error", "Amount must be greater than zero")
                return
            
            if not description:
                messagebox.showerror("Error", "Please enter a description")
                return
            
            self.finance_manager.add_transaction(transaction_type, amount, description)
            self.amount_entry.delete(0, tk.END)
            self.description_entry.delete(0, tk.END)
            self.update_display()
            self.refresh_transaction_list()
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid amount")
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")
    
    def refresh_transaction_list(self):
        if not hasattr(self, 'tree'):
            return
        
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        transactions = self.finance_manager.get_transactions()
        for transaction in transactions:
            self.tree.insert('', tk.END, values=(
                transaction.get('id', ''),
                transaction['type'].capitalize(),
                f"${transaction['amount']:.2f}",
                transaction['description'],
                transaction['date']
            ))
    
    def on_select(self, event):
        selected_item = self.tree.selection()
        if selected_item:
            item_values = self.tree.item(selected_item[0], 'values')
            if item_values:
                transaction_id = int(item_values[0])
                transaction_type = item_values[1].lower()
                amount_str = item_values[2].replace('$', '').strip()
                description = item_values[3]
                
                self.selected_transaction_id = transaction_id
                self.edit_transaction_type.set(transaction_type)
                self.edit_amount_entry.delete(0, tk.END)
                self.edit_amount_entry.insert(0, amount_str)
                self.edit_description_entry.delete(0, tk.END)
                self.edit_description_entry.insert(0, description)
    
    def update_transaction(self):
        if not self.selected_transaction_id:
            messagebox.showwarning("Warning", "Please select a transaction to update")
            return
        
        try:
            amount = float(self.edit_amount_entry.get())
            description = self.edit_description_entry.get().strip()
            transaction_type = self.edit_transaction_type.get()
            
            if amount <= 0:
                messagebox.showerror("Error", "Amount must be greater than zero")
                return
            
            if not description:
                messagebox.showerror("Error", "Please enter a description")
                return
            
            if self.finance_manager.update_transaction(self.selected_transaction_id, transaction_type, amount, description):
                messagebox.showinfo("Success", "Transaction updated successfully")
                self.finance_manager.load_data()
                self.update_display()
                self.refresh_transaction_list()
                self.selected_transaction_id = None
                self.edit_amount_entry.delete(0, tk.END)
                self.edit_description_entry.delete(0, tk.END)
            else:
                messagebox.showerror("Error", "Failed to update transaction")
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid amount")
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")
    
    def delete_transaction(self):
        if not self.selected_transaction_id:
            messagebox.showwarning("Warning", "Please select a transaction to delete")
            return
        
        confirm = messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this transaction?")
        if confirm:
            if self.finance_manager.delete_transaction(self.selected_transaction_id):
                messagebox.showinfo("Success", "Transaction deleted successfully")
                self.finance_manager.load_data()
                self.update_display()
                self.refresh_transaction_list()
                self.selected_transaction_id = None
                self.edit_amount_entry.delete(0, tk.END)
                self.edit_description_entry.delete(0, tk.END)
            else:
                messagebox.showerror("Error", "Failed to delete transaction")
    
    def update_display(self):
        balance = sum_balance_HB(self.finance_manager)
        self.balance_label.config(text=f"Current Balance: ${balance:.2f}")
        
        self.ax.clear()
        
        transactions = self.finance_manager.get_transactions()
        
        if transactions:
            dates = [t['date'] for t in transactions]
            amounts = [t['amount'] if t['type'] == 'income' else -t['amount'] for t in transactions]
            
            cumulative = []
            total = 0
            for amount in amounts:
                total += amount
                cumulative.append(total)
            
            self.ax.plot(range(len(cumulative)), cumulative, marker='o', linestyle='-', linewidth=2, markersize=6)
            self.ax.axhline(y=0, color='r', linestyle='--', alpha=0.5)
            self.ax.set_xlabel('Transaction Number')
            self.ax.set_ylabel('Cumulative Balance ($)')
            self.ax.set_title('Balance Over Time')
            self.ax.grid(True, alpha=0.3)
        else:
            self.ax.text(0.5, 0.5, 'No transactions yet', 
                        horizontalalignment='center', verticalalignment='center',
                        transform=self.ax.transAxes, fontsize=12)
            self.ax.set_xlim(0, 1)
            self.ax.set_ylim(0, 1)
        
        self.fig.tight_layout()
        self.canvas.draw()

if __name__ == "__main__":
    root = tk.Tk()
    application = App(root)
    root.mainloop()

