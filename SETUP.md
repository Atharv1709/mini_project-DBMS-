# Food Order System - Setup Guide

## Prerequisites

### Installing MySQL on Ubuntu/Debian
```bash
sudo apt update
sudo apt install mysql-server -y
sudo systemctl start mysql
sudo systemctl enable mysql
```

### Secure MySQL installation (optional but recommended)
```bash
sudo mysql_secure_installation
```

### Create MySQL user (if needed)
```bash
sudo mysql -u root
```
Then in MySQL prompt:
```sql
CREATE USER 'foodorder'@'localhost' IDENTIFIED BY 'your_password';
GRANT ALL PRIVILEGES ON food_order_system.* TO 'foodorder'@'localhost';
FLUSH PRIVILEGES;
EXIT;
```

## Quick Start

### 1. Clone and navigate to the project
```bash
cd /path/to/mini_project_DBMS
```

### 2. Set up configuration
```bash
cp config.ini.sample config.ini
nano config.ini  # Edit with your MySQL credentials
```

Example `config.ini`:
```ini
[mysql]
host = localhost
user = root
password = your_mysql_password
database = food_order_system
```

### 3. Install Python dependencies
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 4. Initialize the database

**Option A: Using MySQL command line**
```bash
mysql -u root -p < sql/create_db.sql
```

**Option B: Using the application**
- Run the app and click "Init DB from SQL" button

### 5. Run the application
```bash
python app.py
```

## Application Features

### Menu Management
- View all available menu items
- Items are organized by category (Pizza, Salad, Burger, Side, Drink, Dessert, Pasta)
- Add items to cart with custom quantities

### Customer Management
- Create new customers with name, phone, email, and address
- Reuse existing customers for new orders
- View customer list when creating orders

### Order Management
- Add multiple items to cart
- Create orders for customers
- View recent orders with details
- Track order status (Pending by default)

### Database Initialization
- Initialize/reset database from SQL script
- Automatically creates tables and inserts sample menu items

## Using the Application

1. **Browse Menu**: The left panel shows all available menu items with prices
2. **Add to Cart**: Select an item, set quantity, click "Add to Cart"
3. **Create Order**: 
   - Click "Create Order"
   - Choose existing customer or create new one
   - Order is saved to database
4. **View Orders**: Click "View Orders" to see recent orders
5. **Refresh Menu**: If you manually update the database, click "Refresh Menu"

## Troubleshooting

### "Unable to load menu"
- Check that MySQL is running: `sudo systemctl status mysql`
- Verify `config.ini` has correct credentials
- Click "Init DB from SQL" to create/reset database

### "Config file not found"
- Make sure you copied `config.ini.sample` to `config.ini`
- File must be in the same directory as `app.py`

### MySQL Connection Error
- Verify MySQL is running
- Check username and password in `config.ini`
- Ensure user has permissions on the database

### Import Error: mysql.connector
- Activate virtual environment: `source .venv/bin/activate`
- Install dependencies: `pip install -r requirements.txt`

## Database Schema

### Tables
- **menu_items**: Food items with name, description, price, category
- **customers**: Customer information
- **orders**: Order records with customer reference and total
- **order_items**: Line items for each order (many-to-many)

### Sample Data
The database comes with 8 sample menu items:
- Margherita Pizza ($12.99)
- Pepperoni Pizza ($14.99)
- Caesar Salad ($8.99)
- Grilled Chicken Burger ($10.99)
- French Fries ($4.99)
- Coca Cola ($2.99)
- Chocolate Cake ($6.99)
- Pasta Carbonara ($11.99)

## Project Structure
```
mini_project_DBMS/
├── sql/
│   └── create_db.sql       # Database schema and sample data
├── app.py                  # Main application (Tkinter UI)
├── config.ini.sample       # Sample configuration file
├── config.ini              # Your configuration (gitignored)
├── requirements.txt        # Python dependencies
├── .gitignore             # Git ignore rules
├── README.md              # Project overview
└── SETUP.md               # This file
```

## Next Steps / Extensions

- Add menu item management (CRUD operations)
- Update order status (Pending → Preparing → Ready → Delivered)
- Generate order receipts/invoices
- Add authentication for staff
- Implement reporting (sales by day, popular items)
- Add payment tracking
- Export orders to CSV/PDF
