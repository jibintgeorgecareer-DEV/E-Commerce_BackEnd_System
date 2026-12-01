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
| Payments        | Razorpay flow simulated with Python `random` |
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
| POST   | `/order/create-order/`  | Create an order and receive a (mock) Razorpay gateway order ID | Yes |
| POST   | `/order/pay/`           | Verify payment and confirm the order               | Yes           |

#### `POST /order/create-order/`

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
  "Razorpay gateway ID": "razorpay_gateway_ORDER_ID482913",
  "status": "PENDING"
}
```

**Error responses** (`400 Bad Request`)

- `items` missing: asks for an item list, for example `[{'product_id': 1, 'quantity': 2}]`
- Requested quantity is more than available: `"Only <n> stocks left!"`

#### `POST /order/pay/`

**Request body**

```json
{
  "order_id": 12,
  "gateway_order_id": "razorpay_gateway_ORDER_ID482913"
}
```

**Success response** (`201 Created`)

```json
{
  "Message": "Payment verified & Order placed",
  "Payment ID": 7,
  "Order ID": 12,
  "Payment Gateway ID": "razorpay_gateway_PAYMENT_ID521",
  "Gateway Signature": "razorpay_signature__b'...'",
  "Amount Paid": "2499.00",
  "Order Status": "PAID"
}
```

**Error responses** (`400 Bad Request`)

- Order is already paid: `"This order is already paid"`
- `gateway_order_id` does not match the one created for the order: `"Invalid Razorpay ID!"`

---

## Razorpay Mock Payment Flow

Razorpay is **not** connected to the real service. Its behaviour is cloned in `order/razorpay.py` using Python's `random` module, so the full payment flow can be built and tested without a Razorpay account.

| Function                 | What it generates                                       |
|--------------------------|---------------------------------------------------------|
| `razorpay_order_id()`    | A fake gateway order ID, e.g. `razorpay_gateway_ORDER_ID482913` |
| `razorpay_payment_id()`  | A fake payment ID, e.g. `razorpay_gateway_PAYMENT_ID521` |
| `razorpay_signature()`   | A fake signature made from random bytes                 |

**Flow**

```
Customer            Backend (order app)              razorpay.py (mock)
   |                        |                               |
   | POST /order/create-order/                              |
   |----------------------->| razorpay_order_id() --------->|
   |                        |<------------- gateway_order_id|
   |<-----------------------| Order saved as PENDING        |
   |                        |                               |
   | POST /order/pay/       |                               |
   |----------------------->| razorpay_payment_id() ------->|
   |                        | razorpay_signature() -------->|
   |                        |<------- payment_id, signature |
   |<-----------------------| Payment saved, Order = PAID   |
```

1. **Create order:** the backend calculates the total, creates the order with status `PENDING`, and stores the mock gateway order ID.
2. **Pay:** the backend checks that the submitted gateway order ID matches the order, generates a mock payment ID and signature, saves a `Payment` record, and marks the order `PAID`.

To move to real payments later, replace the functions in `order/razorpay.py` with the official Razorpay SDK and verify the signature on the server.

---

## Testing with Postman

1. Start the server with `python manage.py runserver`.
2. Register a **Vendor** and a **Customer** using `/auth/api-register/`.
3. Log in as the Vendor, copy the access token, and set it under **Authorization → Bearer Token**.
4. Add a few products with `/vendor/api-add_product/`.
5. Log in as the Customer and browse with `/store/api-all-products/`.
6. Add items to the cart, or call `/order/create-order/` directly.
7. Call `/order/pay/` with the `order_id` and `gateway_order_id` from step 6.

---

## Future Improvements

- Integrate the real Razorpay SDK with server-side signature verification
- Reduce stock only after successful payment
- Order status tracking for shipping and delivery
- Pagination for product lists
- Product images and reviews
- Automated tests and API documentation with Swagger / OpenAPI

---

## Author

**Jibin T George**
GitHub: [jibintgeorgecareer-DEV](https://github.com/jibintgeorgecareer-DEV)
