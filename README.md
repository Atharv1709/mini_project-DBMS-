# mini_project_DBMS — Food Order System (simple demo)

This workspace contains a simple MySQL database schema for a food-ordering system and a minimal Tkinter-based Python UI to interact with it.

## Files added
- `sql/create_db.sql` — SQL script to create the `food_order_system` database, tables, and sample menu items.
- `app.py` — Simple Tkinter UI to initialize the DB (from SQL), view menu, add items to cart, create orders, and view recent orders.
- `config.ini.sample` — Sample DB credentials file. Copy to `config.ini` and set your credentials.
- `requirements.txt` — Python dependency list.

## Quick setup

1. Install MySQL (if not installed) and create a user with appropriate permissions.
2. Copy the config sample:

```bash
cp config.ini.sample config.ini
# edit config.ini: set user/password/host if needed
```

3. Install Python dependencies (preferably in a venv):

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

4. Initialize the database (two options):

- Option A — from terminal using MySQL client:

  ```bash
  mysql -u root -p < sql/create_db.sql
  ```

- Option B — from the app: run the app and click "Init DB from SQL" (the app will use the credentials in `config.ini`).

5. Run the app:

```bash
python app.py
```

## Usage notes
- The app will display available menu items (items marked `available = 1`).
- You can add items to the cart, create a new customer or choose an existing one, and create orders. Orders and order items are stored in the MySQL database.

## Troubleshooting
- If the app shows "Unable to load menu", check `config.ini` and ensure MySQL is running and `food_order_system` exists (or click Init DB from SQL).
- If you need more features (edit menu, update order status, auth), I can extend the UI.

## Security
- This demo uses plain config files for simplicity. For production, use environment variables or a secrets manager and do not store plaintext passwords in the repo.

## Next steps (optional)
- Add menu management (create/update/delete menu items) in the UI.
- Add order status updates and invoice printing.