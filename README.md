# E-Commerce BackEnd System

A backend-only e-commerce REST API built with **Django REST Framework**. It supports two types of users, **Vendors** and **Customers**, and covers product management, product discovery, cart handling, ordering and a simulated Razorpay payment flow.

There is no frontend. All endpoints were built and tested with **Postman**.

---

## Table of Contents

- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
- [Authentication](#authentication)
- [API Documentation](#api-documentation)
  - [Authentication APIs](#1-authentication-apis)
  - [Vendor APIs](#2-vendor-apis)
  - [Store APIs (Customer)](#3-store-apis-customer)
  - [Cart APIs (Customer)](#4-cart-apis-customer)
  - [Order & Payment APIs (Customer)](#5-order--payment-apis-customer)
- [Razorpay Mock Payment Flow](#razorpay-mock-payment-flow)
- [Testing with Postman](#testing-with-postman)
- [Future Improvements](#future-improvements)

---

## Features

### Customer
- View all products
- Search products by keyword
- Filter products by category
- Filter products by price
- View detailed product information
- Add products to cart, view cart, remove cart items
- Order products directly or order from the cart
- Pay for an order (simulated Razorpay)

### Vendor
- Add products
- Edit products
- Delete products
- View all of their own products
- View orders placed for their products

---

## Tech Stack

| Layer           | Technology                                   |
|-----------------|----------------------------------------------|
| Language        | Python 3.10                                  |
| Framework       | Django, Django REST Framework                |
| Auth            | JWT (`djangorestframework-simplejwt`)        |
| Database        | SQLite                                       |
| Payments        | Razorpay workflow simulated in `order/razorpay.py` |
| API Testing     | Postman                                      |

---

## Project Structure

```
backend/
├── manage.py
├── db.sqlite3
├── BackEnd/                 # Project settings and root URL config
├── authentication/          # Custom user (roles), register, login, profile
├── product_management/      # Vendor-side product CRUD and product orders
├── store/                   # Customer-side product listing, search, filters
├── cart/                    # Cart management
└── order/                   # Orders, payments and the Razorpay mock (razorpay.py)
```

| App                  | Responsibility                                                  |
|----------------------|-----------------------------------------------------------------|
| `authentication`     | User registration, login (JWT), token refresh, user profile     |
| `product_management` | Vendor adds, updates, deletes and lists products; views orders  |
| `store`              | Customer browsing, searching and filtering products             |
| `cart`               | Add to cart, list cart, delete cart item, order the cart        |
| `order`              | Create order, verify payment, Razorpay mock functions           |

---

## Getting Started

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd backend
```

### 2. Create and activate a virtual environment

```bash
python -m venv .my_venv

# Windows
.my_venv\Scripts\activate

# macOS / Linux
source .my_venv/bin/activate
```

### 3. Install dependencies

```bash
pip install django djangorestframework djangorestframework-simplejwt
```

### 4. Apply migrations

```bash
python manage.py migrate
```

### 5. (Optional) Create an admin user

```bash
python manage.py createsuperuser
```

### 6. Run the server

```bash
python manage.py runserver
```

The API is now available at `http://127.0.0.1:8000/`.

---

## Authentication

The API uses **JWT authentication**.

1. Register a user using `/auth/api-register/` (choose a role: Vendor or Customer).
2. Log in using `/auth/api-login/` to receive an access token and a refresh token.
3. Send the access token in the header of every protected request:

```
Authorization: Bearer <your_access_token>
```

4. When the access token expires, get a new one from `/auth/api/token/refresh/`.

---

## API Documentation

**Base URL:** `http://127.0.0.1:8000`

### Root URL Map

| Prefix     | App                  |
|------------|----------------------|
| `/admin/`  | Django admin         |
| `/auth/`   | `authentication`     |
| `/vendor/` | `product_management` |
| `/store/`  | `store`              |
| `/cart/`   | `cart`               |
| `/order/`  | `order`              |

---

### 1. Authentication APIs

| Method | Endpoint                  | Description                              | Auth Required |
|--------|---------------------------|------------------------------------------|---------------|
| POST   | `/auth/api-register/`     | Register a new user (Vendor or Customer) | No            |
| POST   | `/auth/api-login/`        | Login and receive JWT tokens             | No            |
| POST   | `/auth/api/token/refresh/`| Get a new access token using the refresh token | No      |
| GET    | `/auth/api-profile/`      | View the logged-in user's profile        | Yes           |

---

### 2. Vendor APIs

Used by users with the **Vendor** role to manage their products.

| Method | Endpoint                          | Description                                | Auth Required |
|--------|-----------------------------------|--------------------------------------------|---------------|
| POST   | `/vendor/api-add_product/`        | Add a new product                          | Yes (Vendor)  |
| GET    | `/vendor/api-all_products/`       | List the vendor's products                 | Yes (Vendor)  |
| PUT    | `/vendor/api-update_product/<id>` | Update a product by its ID                 | Yes (Vendor)  |
| DELETE | `/vendor/api-delete_product/<id>` | Delete a product by its ID                 | Yes (Vendor)  |
| GET    | `/vendor/api-product_orders/`     | View orders placed for the vendor's products | Yes (Vendor) |

> Example: `PUT /vendor/api-update_product/5` updates the product with ID 5.

---

### 3. Store APIs (Customer)

Used by customers to browse and discover products.

| Method | Endpoint                       | Description                              | Auth Required |
|--------|--------------------------------|------------------------------------------|---------------|
| GET    | `/store/api-all-products/`     | List all available products              | Yes           |
| GET    | `/store/api-search/<keyword>`  | Search products by keyword               | Yes           |
| GET    | `/store/`                      | Get detailed information of a product    | Yes           |
| GET    | `/store/api-category-search/`  | Filter products by category              | Yes           |
| GET    | `/store/api-price-search/`     | Filter products by price                 | Yes           |

> Example: `GET /store/api-search/laptop` returns products matching "laptop".

---

### 4. Cart APIs (Customer)

| Method | Endpoint                          | Description                          | Auth Required |
|--------|-----------------------------------|--------------------------------------|---------------|
| POST   | `/cart/add-to-cart/`              | Add a product to the cart            | Yes           |
| GET    | `/cart/list-cart/`                | View all items in the cart           | Yes           |
| DELETE | `/cart/delete-cart-item/<item_id>`| Remove an item from the cart         | Yes           |
| POST   | `/cart/order-cart/`               | Place an order for the cart items    | Yes           |

---

### 5. Order & Payment APIs (Customer)

| Method | Endpoint                | Description                                        | Auth Required |
|--------|-------------------------|----------------------------------------------------|---------------|
| POST   | `/order/create-order/`  | Create a `PENDING` order and receive a (mock) Razorpay gateway order ID | Yes |
| POST   | `/order/pay/`           | Pay for the order, verify the signature, confirm the order | Yes   |

#### `POST /order/create-order/`

Stage 1: the customer places the order. The backend checks stock, calculates the total, asks the mock Razorpay for a gateway order ID, and saves the order as `PENDING`. Stock is **not** reduced at this stage.

**Request body**

```json
{
  "items": [
    { "product_id": 1, "quantity": 2 },
    { "product_id": 4, "quantity": 1 }
  ]
}
```

**Success response** (`201 Created`)

```json
{
  "message": "Order created successfully",
  "order_id": 12,
  "total_amount": "2499.00",
  "gateway_order_id": "order_a1b2c3d4e5f6",
  "status": "PENDING"
}
```

**Error responses** (`400 Bad Request`)

- `items` missing: `"Item list required! Example: [{'product_id': 1, 'quantity': 2}]"`
- A `product_id` does not exist: `"Product with id <id> does not exist."`
- Requested quantity is more than available: `"Only <n> stock left for <product name>!"`

#### `POST /order/pay/`

Stages 2 and 3: the customer pays at the (mock) Razorpay cashier, then the backend verifies the signature on the receipt. Only the user who created the order can pay for it.

**Request body**

```json
{
  "order_id": 12,
  "gateway_order_id": "order_a1b2c3d4e5f6"
}
```

Optional: add `"success": false` to simulate a failed payment (useful for testing). It defaults to `true`.

**Success response** (`201 Created`)

```json
{
  "Message": "Payment verified & Order placed",
  "Payment ID": 7,
  "Order ID": 12,
  "Gateway Payment ID": "pay_9f8e7d6c5b4a",
  "Gateway Signature": "3b1f...e9a2",
  "Amount Paid": "2499.00",
  "Order Status": "PAID"
}
```

**Error responses**

| Status | Message                                              | Reason                                           |
|--------|------------------------------------------------------|--------------------------------------------------|
| 404    | `"Order not found"`                                  | Order does not exist or belongs to another user  |
| 400    | `"This order is already paid"`                       | Order status is already `PAID`                   |
| 400    | `"Invalid gateway order id!"`                        | `gateway_order_id` does not match the order      |
| 400    | `"Only <n> stock left for <product name>!"`          | Stock ran out between ordering and paying        |
| 400    | `"Payment verification failed"`                      | Signature check failed, order status becomes `FAILED` |

---

## Razorpay Mock Payment Flow

Razorpay is **not** connected to the real service. Its behaviour is cloned in `order/razorpay.py`, so the full payment workflow can be built and tested without a Razorpay account.

Think of the backend as a **shop** and Razorpay as a separate **cashier**. The shop never handles money. It only checks that the cashier confirms the payment.

| Function in `razorpay.py`           | Role                                                                    |
|-------------------------------------|-------------------------------------------------------------------------|
| `create_order()`                    | Cashier opens a bill and returns a gateway order ID                     |
| `pay(order_id, success=True)`       | Customer pays; returns a `payment_id` and a `signature` (the receipt)   |
| `make_signature(order_id, payment_id)` | Creates the "stamp": a SHA-256 hash of order ID + payment ID + a secret key |
| `verify(order_id, payment_id, signature)` | Shop re-creates the stamp and checks it matches the one received  |

**Flow**

```
Customer            Backend (order app)                razorpay.py (mock)
   |                        |                                 |
   | POST /order/create-order/                                |
   |----------------------->| check stock, calculate total    |
   |                        | create_order() ---------------->|
   |                        |<------------- gateway_order_id  |
   |<-----------------------| Order saved as PENDING          |
   |                        |                                 |
   | POST /order/pay/       |                                 |
   |----------------------->| pay() -------------------------->|
   |                        |<------- payment_id + signature  |
   |                        | verify() ---------------------->|
   |                        |<------------- genuine / fake    |
   |<-----------------------| genuine: Payment saved,         |
   |                        |          stock reduced, PAID    |
   |                        | fake:    order marked FAILED    |
```

1. **Create order:** the backend checks stock, calculates the total, gets a gateway order ID from `create_order()`, and saves the order as `PENDING`.
2. **Pay:** the backend confirms the order belongs to the user, is not already paid, and matches the gateway order ID. It then calls `pay()` to get a payment ID and signature.
3. **Verify:** the backend calls `verify()`. If the signature is genuine, it saves a `Payment` record, reduces product stock and marks the order `PAID`. Otherwise the order is marked `FAILED`.

**How the signature works:** only the cashier (Razorpay) and the shop (our server) know the secret key. Both mix the order ID, payment ID and secret key and hash the result. If the two hashes match, the receipt is genuine, so nobody can mark an order paid by sending made-up values.

To move to real payments later, replace the functions in `order/razorpay.py` with the official Razorpay SDK. Real Razorpay uses HMAC-SHA256 for signatures, and the payment itself happens in Razorpay Checkout on the frontend.

---

## Testing with Postman

1. Start the server with `python manage.py runserver`.
2. Register a **Vendor** and a **Customer** using `/auth/api-register/`.
3. Log in as the Vendor, copy the access token, and set it under **Authorization → Bearer Token**.
4. Add a few products with `/vendor/api-add_product/`.
5. Log in as the Customer and browse with `/store/api-all-products/`.
6. Add items to the cart, or call `/order/create-order/` directly.
7. Call `/order/pay/` with the `order_id` and `gateway_order_id` from step 6. Expect status `PAID` and reduced stock.
8. To test failure, create another order and call `/order/pay/` with `"success": false`. Expect a 400 and status `FAILED`.

---

## Future Improvements

- Integrate the real Razorpay SDK with server-side signature verification
- Order status tracking for shipping and delivery
- Pagination for product lists
- Product images and reviews
- Automated tests and API documentation with Swagger / OpenAPI

---

## Author

**Jibin T George**
GitHub: [jibintgeorgecareer-DEV](https://github.com/jibintgeorgecareer-DEV)
