# Food Order System UI - Quick Reference

## Application Window Layout

```
┌─────────────────────────────────────────────────────────────────────┐
│                     Food Order System                                │
├────────────────────────────────┬────────────────────────────────────┤
│         MENU ITEMS             │           CART                      │
├────────────────────────────────┼────────────────────────────────────┤
│                                │                                     │
│  Margherita Pizza — $12.99     │  Pepperoni Pizza x2 — $29.98       │
│  Pepperoni Pizza — $14.99      │  French Fries x1 — $4.99           │
│  Caesar Salad — $8.99          │  Coca Cola x2 — $5.98              │
│  Grilled Chicken Burger — $10.99│  ---                              │
│  French Fries — $4.99          │  Total: $40.95                     │
│  Coca Cola — $2.99             │                                     │
│  Chocolate Cake — $6.99        │                                     │
│  Pasta Carbonara — $11.99      │                                     │
│                                │                                     │
│  Quantity: [1]                 │  [Clear Cart]                      │
│  [Add to Cart]                 │  [Create Order]                    │
│                                │  [View Orders]                     │
│                                │  [Init DB from SQL]                │
│                                │  [Refresh Menu]                    │
└────────────────────────────────┴────────────────────────────────────┘
```

## Key Features

### Left Panel - Menu Items
- Shows all available menu items from database
- Format: `Item Name — $Price [Category]`
- Select an item to add to cart
- Set quantity before adding

### Right Panel - Cart & Controls
- Displays items added to cart
- Shows quantity and subtotal per item
- Displays total amount at bottom
- Action buttons for order management

## Button Functions

### Add to Cart
- Adds selected menu item to cart with specified quantity
- Cart updates automatically

### Clear Cart
- Removes all items from cart
- Does not affect saved orders

### Create Order
- Prompts to select existing customer or create new
- Saves order to database
- Clears cart after successful order

### View Orders
- Opens new window showing recent orders
- Displays: Order ID, Date, Total, Status, Customer Name
- Shows last 50 orders

### Init DB from SQL
- Runs `sql/create_db.sql` script
- Creates database and tables
- Inserts sample menu items
- Use this for initial setup or reset

### Refresh Menu
- Reloads menu items from database
- Use after manual database updates

## Customer Dialog Flow

When creating an order:
1. System asks: "Use existing customer?"
2. If YES: Shows list of recent customers, enter customer ID
3. If NO: Prompts for new customer details:
   - Name (required)
   - Phone (optional)
   - Email (optional)
   - Address (optional)

## Order Creation Process

```
1. Add items to cart → 2. Click "Create Order" → 3. Select/Create customer
                                                            ↓
                                                   4. Order saved to DB
                                                            ↓
                                                   5. Cart cleared
                                                            ↓
                                                   6. Confirmation shown
```

## Database Tables Used

### menu_items
- Stores food items with prices
- Categories: Pizza, Salad, Burger, Side, Drink, Dessert, Pasta

### customers
- Customer contact information
- Reusable across multiple orders

### orders
- Order header with total and status
- Links to customer

### order_items
- Individual items in each order
- Links orders to menu items with quantities

## Error Messages

| Message | Cause | Solution |
|---------|-------|----------|
| "Unable to load menu" | DB not connected | Check config.ini, run "Init DB from SQL" |
| "Config file not found" | config.ini missing | Copy config.ini.sample to config.ini |
| "No selection" | No menu item selected | Select an item before adding to cart |
| "Empty Cart" | Trying to order with empty cart | Add items to cart first |
| "DB Error" | Database connection issue | Check MySQL is running and credentials |

## Tips

- Use arrow keys to navigate menu items
- Press Tab to switch between panels
- Double-check quantity before adding to cart
- View orders frequently to track business
- Keep customer information up to date
- Use "Refresh Menu" if items don't appear after DB changes

## Color Coding

- **Green button** (Add to Cart): Primary action
- **Orange button** (Clear Cart): Caution action
- **Blue button** (Create Order): Important action
- **Gray buttons**: Utility functions

## Sample Workflow

```
1. Start application
2. Click "Init DB from SQL" (first time only)
3. Menu appears with 8 sample items
4. Select "Pepperoni Pizza", set quantity to 2
5. Click "Add to Cart"
6. Select "Coca Cola", keep quantity 1
7. Click "Add to Cart"
8. Click "Create Order"
9. Choose "No" for new customer
10. Enter customer name: "John Doe"
11. Enter phone: "555-1234"
12. Skip email and address
13. Order created successfully!
14. Click "View Orders" to see your order
```
