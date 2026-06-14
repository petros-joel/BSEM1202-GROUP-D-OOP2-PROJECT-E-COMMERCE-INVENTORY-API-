APEX WEAR - FASHION AT ITS PEAK

E-Commerce REST API Documentation

PROJECT OVERVIEW
Apex Wear is a complete e-commerce backend API for a premium clothing brand based in Sierra Leone. The system handles user registration, authentication, product management, and admin controls. This API follows industry standards including RESTful design, JWT authentication, and PostgreSQL database integration.


COMPANY INFORMATION
Owners:
Petros Joel Kamara (Co-Owner / Lead Developer)
Adama Caroline Bangura (Co-Owner / Documentation)
General Manager:
Alhaji Baba Mansaray

Brand Slogan: Fashion at its Peak


TECHNOLOGY STACK
Framework: FastAPI - Modern Python web framework for building APIs
Database: PostgreSQL - Production-ready relational database
ORM: SQLAlchemy - Database interaction and object mapping
Authentication: JWT (JSON Web Tokens) with OAuth2 password flow
Password Security: SHA256 Crypt for secure password hashing
Server: Uvicorn - ASGI server for running FastAPI

FEATURES
For Everyone (Public Access)
 View all products in the catalog
 View individual product details
 Register new customer account
 View company information

For Logged In Users
View personal profile information

For Admin Users (Petros and Adama only)
 Create new products
 Update existing product details
 Delete or deactivate products
 Manage inventory stock levels

DEFAULT LOGIN ACCOUNTS
Username: petros
Password: Admin@123
Role: Admin (Full Access)
Username: adama
Password: Adama@123
Role: Admin (Full Access)
Username: alhaji
Password: GM@123
Role: Manager (View Only)

API ENDPOINTS GUIDE
Authentication Endpoints
POST /register
Description: Create a new user account
Who can use: Everyone
What you need: username, email, password, full_name

POST /token
Description: Login to get JWT access token
Who can use: Everyone
What you need: username, password

GET /users/me
Description: View your profile information
Who can use: Logged in users

Product Endpoints
GET /products
Description: View all products in catalog
Who can use: Everyone

GET /products/{id}
Description: View single product details
Who can use: Everyone

POST /products
Description: Add a new product to catalog
Who can use: Admin only
What you need: name, price, category, description, stock_quantity

PUT /products/{id}
Description: Update existing product
Who can use: Admin only
What you need: Any product fields you want to change

DELETE /products/{id}
Description: Remove product from catalog
Who can use: Admin only

General Endpoints
GET /
Description: Company information and API status
Who can use: Everyone

GET /docs
Description: Interactive Swagger UI documentation
Who can use: Everyone

GET /redoc
Description: Clean ReDoc documentation
Who can use: Everyone


HOW TO INSTALL AND RUN
Step 1: Install Python Packages

Open terminal and run:
pip install fastapi uvicorn sqlalchemy asyncpg psycopg2-binary passlib python-jose[cryptography] python-multipart
Step 2: Create PostgreSQL Database
Open pgAdmin
Enter your password: 160407
Right-click on Databases
Click Create then Database
Name the database: apexwear
Click Save

Step 3: Run the Server
In terminal, run:
uvicorn main:app --reload 04 pyhton main.py

You should see messages confirming:
Database tables created successfully
Default users created (Petros, Adama, Alhaji)
Server running on http://localhost:8000

Step 4: Access the API
Open your browser and go to:
http://localhost:8000/docs

This opens the Swagger UI where you can test all endpoints.
HOW TO USE THE API

Step 1: Register a User
In Swagger UI, find POST /register
Click Try it out
Enter your information
Click Execute
You will receive a success message with your user ID

Step 2: Login as Admin
Find POST /token
Click Try it out
Enter username: petros
Enter password: Admin@123
Click Execute
Copy the access_token value from the response

Step 3: Authorize Swagger
Click the Authorize button at the top right
Enter: Bearer (paste your token here)
Click Authorize
Click Close

Now you are logged in as admin.
Step 4: Create a Product

Find POST /products
Click Try it out
Enter product details:

 name: "Apex Hoodie"
  price: 59.99
  category: "Streetwear"
  description: "Premium cotton hoodie"
  stock_quantity: 50
  Click Execute

The product will be created and saved to your database.
Step 5: View Products
Find GET /products
Click Try it out
Click Execute
You will see all products in the catalog.

HOW TO SEE YOUR DATA IN PGADMIN
Open pgAdmin

Navigate to: Servers → PostgreSQL → Databases → apexwear → Schemas → public → Tables
You will see four tables:

 users (stores all customer and admin accounts)
 products (stores all clothing products)
 orders (stores customer purchases)
 order_items (stores items within orders)

To view data in any table:
Right-click on the table name
Select View/Edit Data
Select All Rows

You will see all users, products, and orders stored in your database.


COMMON ISSUES AND SOLUTIONS
Problem: ModuleNotFoundError when running the server
Solution: Run pip install again with all required packages
Problem: Cannot connect to database
Solution: Make sure PostgreSQL service is running on your computer
Problem: Database "apexwear" does not exist
Solution: Create the database in pgAdmin before running the server
Problem: Authentication failed when logging in
Solution: Use the correct username and password from the default accounts list
Problem: 401 Unauthorized when creating product
Solution: You must login first and add the token to Authorize button
Problem: 403 Forbidden when creating product
Solution: You must login as admin (petros or adama), not as a regular user
Problem: Port 8000 already in use
Solution: Change port by running: uvicorn main:app --reload --port 8001

SDG ALIGNMENT
This project supports UN Sustainable Development Goal 8: Decent Work and Economic Growth.
How Apex Wear contributes:
 Creates digital infrastructure for fashion businesses in Sierra Leone
 Enables online employment opportunities for youth
 Provides free open-source e-commerce technology
 Supports local economic growth through digital commerce
 Reduces barriers to online business for entrepreneurs

PROJECT STATUS

Requirement                        Status
FastAPI Framework                  Complete
CRUD Operations                    Complete
PostgreSQL Integration             Complete
JWT Authentication                 Complete
Dependency Injection               Complete
REST Standards                     Complete
Swagger and ReDoc Documentation    Complete
Asynchronous Programming           Complete
Type Annotations                   Complete
SDG Alignment                      Complete
Open Source License                Complete


PROJECT FILES
main.py - Main application with all API endpoints
db.py - Database connection and session management
models.py - Database table definitions using SQLAlchemy
requirements.txt - List of Python packages needed
README.md - This documentation file

COURSE INFORMATION
Course: PROG315 - Object-Oriented Programming 2
Semester: 4 (March 2026 - July 2026)
Examiner: Amandus Benjamin Coker
Institution: Faculty of Information & Communications Technology
Project Type: Group Project

LICENSE
This project is released under the MIT License. It is an open-source Digital Public Good. Anyone may freely use, modify, and distribute this software.


CONTACT
For questions or support regarding this project, please contact:
Petros Joel Kamara - Owner
Adama Caroline Bangura - Co-Owner
Alhaji Baba Mansaray

ACKNOWLEDGEMENTS
Special thanks to Examiner Amandus Benjamin Coker for guidance throughout this project. Additional thanks to the Faculty of Information & Communications Technology for providing the resources needed to complete this work.


CONCLUSION
The Apex Wear e-commerce API successfully delivers a complete backend solution for online retail operations. All course requirements have been met including FastAPI implementation, PostgreSQL integration, JWT authentication, REST standards, and SDG alignment. The system is production-ready, well-documented, and available as open-source software for the benefit of other businesses in Sierra Leone.


Apex Wear - Fashion at its Peak

