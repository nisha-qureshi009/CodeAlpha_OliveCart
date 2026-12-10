# OliveCart — Django E-Commerce Website

🌐 **Live Website:** https://nishaqureshii.pythonanywhere.com/
# 🛍️ OliveCart — Django E-Commerce Website

OliveCart is a modern and responsive e-commerce web application developed using Django, Python, HTML, CSS, and JavaScript. It provides customers with a smooth shopping experience through product browsing, shopping cart management, secure authentication, checkout, and order tracking.

## ✨ Features

### Customer Features
- User registration and login
- Browse products and product details
- Product categories
- Add products to shopping cart
- Update product quantities
- Remove products from cart
- Checkout with delivery information
- Cash on Delivery option
- Order confirmation page
- My Orders page with order status

### Admin Features
- Manage products
- Upload product images
- View customer orders
- View order details and purchased items
- Update order status
- Manage product stock

## 🛠️ Technologies Used

- Python
- Django
- SQLite
- HTML5
- CSS3
- JavaScript
- Bootstrap-style responsive design principles
- Pillow
- python-dotenv

## 🎨 Design

OliveCart uses an elegant Olive Green and Cream color palette to create a clean and premium shopping experience.

## 📁 Project Structure

```text
CodeAlpha_OliveCart/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│
├── store/
│   ├── migrations/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│
├── templates/
│   ├── index.html
│   ├── cart.html
│   ├── checkout.html
│   ├── product_detail.html
│   ├── order_success.html
│   ├── order_history.html
│   ├── login.html
│   └── register.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   ├── js/
│   └── images/
│
├── media/
├── .env
├── .gitignore
├── manage.py
└── requirements.txt
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/CodeAlpha_OliveCart.git
```

### 2. Open the Project Folder

```bash
cd CodeAlpha_OliveCart
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

Windows PowerShell:

```powershell
.\venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Create a .env File

Create a `.env` file in the project root folder and configure:

```env
SECRET_KEY=your_own_secret_key
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost
```

Generate your own Django secret key. Never share your real secret key publicly.

### 7. Apply Database Migrations

```bash
python manage.py migrate
```

### 8. Create an Admin Account

```bash
python manage.py createsuperuser
```

### 9. Run the Development Server

```bash
python manage.py runserver
```

Open the website:

http://127.0.0.1:8000/

Admin Panel:

http://127.0.0.1:8000/admin/

## 🛒 Order Process

1. Register or log in.
2. Browse available products.
3. Add products to the shopping cart.
4. Update quantities or remove items.
5. Enter delivery details at checkout.
6. Place the order using Cash on Delivery.
7. View order confirmation and track orders through My Orders.

## 🔐 Security

- Django authentication system
- CSRF protection on POST forms
- Environment-based secret key configuration
- Sensitive files excluded through `.gitignore`

## 👩‍💻 Developer

**Nisha Qureshi**

GitHub: https://github.com/nishaqureshi

LinkedIn: https://www.linkedin.com/in/nisha-qureshi-97b062285/

## 📌 Internship Project

Developed as part of the CodeAlpha Internship Program.

---

⭐ Thank you for visiting OliveCart!
