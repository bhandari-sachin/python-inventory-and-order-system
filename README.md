# Mini Amazon (Console + PostgreSQL + SQLAlchemy ORM)

## 1. Setup

### 1.1 Create Database
```bash
createdb mini_amazon
```

### 1.2 Environment Configuration
Create a `.env` file:

```bash
copy .env.example -> .env
```

Edit `DATABASE_URL` if needed.

### 1.3 Install Dependencies
```bash
pip install -r requirements.txt
```

### 1.4 Run Application
```bash
python main.py
```

### Notes
- Tables are created automatically on first run.
- The first registered user becomes **admin**.

---

## 2. Features Implemented

### 2.1 User Management
- User registration with **unique usernames**
- Secure password hashing using **PBKDF2 (hashlib)**
- Login authentication
- Automatic admin role assignment (first registered user)

---

### 2.2 Product Management
- View all active products
- Search products by name
- Stock tracking

**Admin capabilities:**
- Add new products
- Update product details
- Deactivate products

---

### 2.3 Shopping Cart
- Add items to cart
- Update quantity
- Remove items
- Stock validation when adding/updating

---

### 2.4 Checkout System
- Transaction-safe checkout
- Stock re-validation before purchase
- Row locking (`SELECT FOR UPDATE`)
- Automatic stock deduction
- Order and order item creation
- Cart cleared after successful checkout

#### Shipping Rules
- Free shipping for orders ≥ 100
- Flat 10 shipping fee otherwise

---

## 3. Data Storage

All data is stored in a **PostgreSQL database** using **SQLAlchemy ORM**.

---

## 3.1 Database Tables

### users
- `id`
- `username` (unique)
- `password_hash`
- `password_salt`
- `is_admin`
- `created_at`

### products
- `id`
- `product_code` (unique)
- `name`
- `price`
- `stock`
- `is_active`

### cart_items
- `user_id`
- `product_id`
- `qty`

### orders
- `id`
- `order_code`
- `user_id`
- `subtotal`
- `shipping`
- `discount`
- `total`
- `created_at`

### order_items
- `id`
- `order_id`
- `product_id`
- `qty`
- `unit_price`

---

## 3.2 Password Security

Passwords are:
- Hashed using **PBKDF2-HMAC-SHA256**
- Salted with a unique random salt
- Never stored in plain text

---

## 4. Known Limitations

- Console-based interface (no graphical UI)
- No payment gateway integration (checkout is simulated)
- No receipt export functionality
- No discount code support
- No pagination for large product lists
- No automated test suite
- No REST API or web frontend
- Designed for single-user console interaction
