import tkinter as tk
from tkinter import messagebox, simpledialog
import configparser
import os
import mysql.connector

CONFIG_PATH = 'config.ini'


def load_config(path=CONFIG_PATH):
    config = configparser.ConfigParser()
    if not os.path.exists(path):
        raise FileNotFoundError(f"Config file '{path}' not found. Copy 'config.ini.sample' to 'config.ini' and set DB credentials.")
    config.read(path)
    db = config['mysql']
    return db


def connect_db():
    db = load_config()
    conn = mysql.connector.connect(
        host=db.get('host', 'localhost'),
        user=db.get('user', 'root'),
        password=db.get('password', ''),
        database=db.get('database', 'food_order_system')
    )
    return conn


class FoodOrderApp:
    def __init__(self, root):
        self.root = root
        root.title('Food Order System')

        # Left: Menu
        self.menu_frame = tk.Frame(root)
        self.menu_frame.grid(row=0, column=0, padx=10, pady=10, sticky='n')

        tk.Label(self.menu_frame, text='Menu Items', font=('Arial', 14, 'bold')).pack()
        self.menu_listbox = tk.Listbox(self.menu_frame, width=50, height=15)
        self.menu_listbox.pack()

        qty_frame = tk.Frame(self.menu_frame)
        qty_frame.pack(pady=5)
        tk.Label(qty_frame, text='Quantity:').pack(side='left')
        self.qty_var = tk.IntVar(value=1)
        tk.Entry(qty_frame, textvariable=self.qty_var, width=4).pack(side='left')

        tk.Button(self.menu_frame, text='Add to Cart', command=self.add_to_cart, bg='green', fg='white').pack(pady=5)

        # Right: Cart and actions
        self.cart_frame = tk.Frame(root)
        self.cart_frame.grid(row=0, column=1, padx=10, pady=10, sticky='n')

        tk.Label(self.cart_frame, text='Cart', font=('Arial', 14, 'bold')).pack()
        self.cart_listbox = tk.Listbox(self.cart_frame, width=50, height=15)
        self.cart_listbox.pack()

        tk.Button(self.cart_frame, text='Clear Cart', command=self.clear_cart, bg='orange').pack(pady=5)
        tk.Button(self.cart_frame, text='Create Order', command=self.create_order, bg='blue', fg='white').pack(pady=5)
        tk.Button(self.cart_frame, text='View Orders', command=self.view_orders).pack(pady=5)
        tk.Button(self.cart_frame, text='Init DB from SQL', command=self.init_db_from_sql).pack(pady=5)
        tk.Button(self.cart_frame, text='Refresh Menu', command=self.refresh_menu).pack(pady=5)

        self.menu_items = []  # list of dicts: item_id, item_name, price
        self.cart = []
        self.refresh_menu()

    def init_db_from_sql(self):
        if not os.path.exists('sql/create_db.sql'):
            messagebox.showerror('Error', "SQL file 'sql/create_db.sql' not found.")
            return
        db = load_config()
        try:
            # connect without database to create it first
            conn = mysql.connector.connect(host=db.get('host', 'localhost'), user=db.get('user', 'root'), password=db.get('password', ''))
            cursor = conn.cursor()
            with open('sql/create_db.sql', 'r') as f:
                sql = f.read()
            for stmt in sql.split(';'):
                s = stmt.strip()
                if s:
                    cursor.execute(s)
            conn.commit()
            cursor.close()
            conn.close()
            messagebox.showinfo('Success', 'Database initialized from SQL script.')
            self.refresh_menu()
        except Exception as e:
            messagebox.showerror('DB Error', str(e))

    def refresh_menu(self):
        try:
            conn = connect_db()
            cursor = conn.cursor(dictionary=True)
            cursor.execute('SELECT item_id, item_name, price, category FROM menu_items WHERE available = 1 ORDER BY category, item_name')
            items = cursor.fetchall()
            cursor.close()
            conn.close()
            self.menu_items = items
            self.menu_listbox.delete(0, tk.END)
            for it in items:
                self.menu_listbox.insert(tk.END, f"{it['item_name']} — ${it['price']:.2f} [{it['category']}]")
        except Exception as e:
            # Show an informational message but don't crash
            self.menu_listbox.delete(0, tk.END)
            self.menu_listbox.insert(tk.END, 'Unable to load menu. Check DB connection.')
            self.menu_listbox.insert(tk.END, 'Run "Init DB from SQL" button.')
            print('Error loading menu:', e)

    def add_to_cart(self):
        sel = self.menu_listbox.curselection()
        if not sel:
            messagebox.showwarning('No selection', 'Select a menu item first')
            return
        idx = sel[0]
        item = self.menu_items[idx]
        qty = max(1, int(self.qty_var.get() or 1))
        # Add to cart
        self.cart.append({'item_id': item['item_id'], 'name': item['item_name'], 'price': float(item['price']), 'qty': qty})
        self.refresh_cart()

    def clear_cart(self):
        self.cart = []
        self.refresh_cart()

    def refresh_cart(self):
        self.cart_listbox.delete(0, tk.END)
        total = 0.0
        for c in self.cart:
            line = f"{c['name']} x{c['qty']} — ${c['price'] * c['qty']:.2f}"
            self.cart_listbox.insert(tk.END, line)
            total += c['price'] * c['qty']
        self.cart_listbox.insert(tk.END, '---')
        self.cart_listbox.insert(tk.END, f"Total: ${total:.2f}")

    def create_order(self):
        if not self.cart:
            messagebox.showwarning('Empty Cart', 'Add items to cart before creating order')
            return
        # Ask for customer or create new
        action = messagebox.askquestion('Customer', 'Do you want to use an existing customer?')
        customer_id = None
        conn = None
        try:
            conn = connect_db()
            cursor = conn.cursor()
            if action == 'yes':
                # list customers
                cursor.execute('SELECT customer_id, name FROM customers ORDER BY created_at DESC LIMIT 50')
                rows = cursor.fetchall()
                if not rows:
                    messagebox.showinfo('No customers', 'No customers found. Creating a new customer.')
                    customer_id = self._create_customer_dialog(cursor)
                else:
                    # ask user to pick by id
                    choices = '\n'.join([f"{r[0]}: {r[1]}" for r in rows])
                    ans = simpledialog.askstring('Choose customer', 'Enter customer id:\n' + choices)
                    try:
                        customer_id = int(ans) if ans else None
                    except:
                        customer_id = None
                    if not customer_id:
                        messagebox.showwarning('Invalid', 'Invalid customer id — creating new customer')
                        customer_id = self._create_customer_dialog(cursor)
            else:
                customer_id = self._create_customer_dialog(cursor)

            if not customer_id:
                messagebox.showerror('No customer', 'Customer not set — order cancelled')
                return

            # compute total
            total = sum([c['price'] * c['qty'] for c in self.cart])
            cursor.execute('INSERT INTO orders (customer_id, total_amount, status) VALUES (%s, %s, %s)', (customer_id, total, 'Pending'))
            order_id = cursor.lastrowid
            for c in self.cart:
                cursor.execute('INSERT INTO order_items (order_id, item_id, quantity, price) VALUES (%s, %s, %s, %s)',
                               (order_id, c['item_id'], c['qty'], c['price']))
            conn.commit()
            cursor.close()
            messagebox.showinfo('Order Created', f'Order #{order_id} created for customer #{customer_id}\nTotal: ${total:.2f}')
            self.cart = []
            self.refresh_cart()
        except Exception as e:
            messagebox.showerror('DB Error', str(e))
            if conn:
                conn.rollback()
        finally:
            if conn:
                conn.close()

    def _create_customer_dialog(self, cursor):
        name = simpledialog.askstring('Customer Name', 'Enter customer name:')
        if not name:
            return None
        phone = simpledialog.askstring('Phone', 'Phone (optional):')
        email = simpledialog.askstring('Email', 'Email (optional):')
        address = simpledialog.askstring('Address', 'Address (optional):')
        cursor.execute('INSERT INTO customers (name, phone, email, address) VALUES (%s, %s, %s, %s)', (name, phone, email, address))
        return cursor.lastrowid

    def view_orders(self):
        try:
            conn = connect_db()
            cursor = conn.cursor()
            cursor.execute('''
                SELECT o.order_id, o.order_date, o.total_amount, o.status, c.name 
                FROM orders o 
                LEFT JOIN customers c ON o.customer_id = c.customer_id 
                ORDER BY o.order_date DESC 
                LIMIT 50
            ''')
            rows = cursor.fetchall()
            cursor.close()
            conn.close()
            
            if not rows:
                messagebox.showinfo('Recent Orders', 'No orders found.')
                return
            
            # Create a new window to display orders
            order_win = tk.Toplevel(self.root)
            order_win.title('Recent Orders')
            order_win.geometry('700x400')
            
            tk.Label(order_win, text='Recent Orders', font=('Arial', 14, 'bold')).pack(pady=5)
            
            # Create text widget with scrollbar
            text_frame = tk.Frame(order_win)
            text_frame.pack(fill='both', expand=True, padx=10, pady=10)
            
            scrollbar = tk.Scrollbar(text_frame)
            scrollbar.pack(side='right', fill='y')
            
            text = tk.Text(text_frame, yscrollcommand=scrollbar.set, font=('Courier', 10))
            text.pack(side='left', fill='both', expand=True)
            scrollbar.config(command=text.yview)
            
            # Header
            text.insert('end', f"{'ID':<6} {'Date':<20} {'Total':<10} {'Status':<12} {'Customer'}\n")
            text.insert('end', '-' * 80 + '\n')
            
            for r in rows:
                order_id, order_date, total, status, cust_name = r
                text.insert('end', f"{order_id:<6} {str(order_date):<20} ${total:<9.2f} {status:<12} {cust_name or 'N/A'}\n")
            
            text.config(state='disabled')
            
        except Exception as e:
            messagebox.showerror('DB Error', str(e))


def main():
    root = tk.Tk()
    app = FoodOrderApp(root)
    root.mainloop()


if __name__ == '__main__':
    main()
