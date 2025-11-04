import sqlite3
from datetime import datetime

class Finance_HB:
    def __init__(self):
        self.db_file = 'budget_data.db'
        self.init_database()
        self.transactions = []
        self.load_data()
    
    def init_database(self):
        try:
            conn = sqlite3.connect(self.db_file)
            cursor = conn.cursor()
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS transactions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    type TEXT NOT NULL,
                    amount REAL NOT NULL,
                    description TEXT NOT NULL,
                    date TEXT NOT NULL
                )
            ''')
            conn.commit()
            conn.close()
        except Exception:
            pass
    
    def load_data(self):
        try:
            conn = sqlite3.connect(self.db_file)
            cursor = conn.cursor()
            cursor.execute('SELECT id, type, amount, description, date FROM transactions ORDER BY id')
            rows = cursor.fetchall()
            conn.close()
            
            self.transactions = []
            for row in rows:
                self.transactions.append({
                    'id': row[0],
                    'type': row[1],
                    'amount': float(row[2]),
                    'description': row[3],
                    'date': row[4]
                })
        except Exception:
            pass
    
    def add_transaction(self, transaction_type, amount, description):
        date_str = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        try:
            conn = sqlite3.connect(self.db_file)
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO transactions (type, amount, description, date)
                VALUES (?, ?, ?, ?)
            ''', (transaction_type, float(amount), description, date_str))
            transaction_id = cursor.lastrowid
            conn.commit()
            conn.close()
            
            transaction = {
                'id': transaction_id,
                'type': transaction_type,
                'amount': float(amount),
                'description': description,
                'date': date_str
            }
            self.transactions.append(transaction)
            return transaction
        except Exception:
            pass
        return None
    
    def update_transaction(self, transaction_id, transaction_type, amount, description):
        try:
            conn = sqlite3.connect(self.db_file)
            cursor = conn.cursor()
            cursor.execute('''
                UPDATE transactions 
                SET type = ?, amount = ?, description = ?
                WHERE id = ?
            ''', (transaction_type, float(amount), description, transaction_id))
            conn.commit()
            conn.close()
            
            for transaction in self.transactions:
                if transaction.get('id') == transaction_id:
                    transaction['type'] = transaction_type
                    transaction['amount'] = float(amount)
                    transaction['description'] = description
                    break
            return True
        except Exception:
            return False
    
    def delete_transaction(self, transaction_id):
        try:
            conn = sqlite3.connect(self.db_file)
            cursor = conn.cursor()
            cursor.execute('DELETE FROM transactions WHERE id = ?', (transaction_id,))
            conn.commit()
            conn.close()
            
            self.transactions = [t for t in self.transactions if t.get('id') != transaction_id]
            return True
        except Exception:
            return False
    
    def get_transactions(self):
        return self.transactions
    
    def get_income_data(self):
        income_data = []
        for transaction in self.transactions:
            if transaction['type'] == 'income':
                income_data.append({
                    'amount': transaction['amount'],
                    'description': transaction['description'],
                    'date': transaction['date']
                })
        return income_data
    
    def get_expense_data(self):
        expense_data = []
        for transaction in self.transactions:
            if transaction['type'] == 'expense':
                expense_data.append({
                    'amount': transaction['amount'],
                    'description': transaction['description'],
                    'date': transaction['date']
                })
        return expense_data

def sum_balance_HB(finance_manager):
    total_income = sum(transaction['amount'] for transaction in finance_manager.transactions if transaction['type'] == 'income')
    total_expense = sum(transaction['amount'] for transaction in finance_manager.transactions if transaction['type'] == 'expense')
    return total_income - total_expense

