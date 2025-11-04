-- Food Order System Database Schema
-- Run this script in MySQL to create the database and tables

CREATE DATABASE IF NOT EXISTS food_order_system;
USE food_order_system;

-- Table for food items/menu
CREATE TABLE IF NOT EXISTS menu_items (
    item_id INT AUTO_INCREMENT PRIMARY KEY,
    item_name VARCHAR(100) NOT NULL,
    description TEXT,
    price DECIMAL(10, 2) NOT NULL,
    category VARCHAR(50),
    available BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Table for customers
CREATE TABLE IF NOT EXISTS customers (
    customer_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    phone VARCHAR(20),
    email VARCHAR(100),
    address TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Table for orders
CREATE TABLE IF NOT EXISTS orders (
    order_id INT AUTO_INCREMENT PRIMARY KEY,
    customer_id INT,
    order_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    total_amount DECIMAL(10, 2) NOT NULL,
    status VARCHAR(50) DEFAULT 'Pending',
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id) ON DELETE SET NULL
);

-- Table for order items (many-to-many relationship between orders and menu items)
CREATE TABLE IF NOT EXISTS order_items (
    order_item_id INT AUTO_INCREMENT PRIMARY KEY,
    order_id INT NOT NULL,
    item_id INT NOT NULL,
    quantity INT NOT NULL DEFAULT 1,
    price DECIMAL(10, 2) NOT NULL,
    FOREIGN KEY (order_id) REFERENCES orders(order_id) ON DELETE CASCADE,
    FOREIGN KEY (item_id) REFERENCES menu_items(item_id) ON DELETE CASCADE
);

-- Insert sample menu items
INSERT INTO menu_items (item_name, description, price, category) VALUES
('Margherita Pizza', 'Classic pizza with tomato and mozzarella', 12.99, 'Pizza'),
('Pepperoni Pizza', 'Pizza with pepperoni and cheese', 14.99, 'Pizza'),
('Caesar Salad', 'Fresh romaine lettuce with Caesar dressing', 8.99, 'Salad'),
('Grilled Chicken Burger', 'Juicy grilled chicken burger with veggies', 10.99, 'Burger'),
('French Fries', 'Crispy golden fries', 4.99, 'Side'),
('Coca Cola', 'Refreshing cola drink', 2.99, 'Drink'),
('Chocolate Cake', 'Rich chocolate cake slice', 6.99, 'Dessert'),
('Pasta Carbonara', 'Creamy pasta with bacon', 11.99, 'Pasta');
