# SmartCart

SmartCart is a Flask-based e-commerce web application with separate admin and user modules. It supports product management, user authentication, cart handling, order placement, invoice generation, and online payment integration.

## Features

- Admin dashboard for adding, viewing, updating, and deleting products
- Admin login and OTP-based signup
- User signup/login with OTP verification
- Product browsing and product details page
- Shopping cart and checkout flow
- Order success and invoice generation
- Razorpay payment integration
- Email notifications using Flask-Mail

## Tech Stack

- Python
- Flask
- MySQL
- Flask-Mail
- bcrypt
- Razorpay
- Jinja2 templates

## Project Structure

- app.py: Main Flask application and routes
- config.py: Database, email, and payment configuration
- templates/: HTML templates for admin and user pages
- static/: CSS, images, and uploaded files
- utils/pdf_generator.py: Invoice PDF generation

## Prerequisites

- Python 3.8+
- MySQL Server
- A Gmail account for SMTP (or another supported email provider)

## Setup Instructions

1. Clone the repository.
2. Create and activate a virtual environment.
3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Create a MySQL database named `smartcart_db`.
5. Update the database, email, and payment settings in `config.py`.
6. Run the application:

   ```bash
   python app.py
   ```

7. Open your browser and visit:

   ```text
   http://127.0.0.1:5000/
   ```

## Notes

- The app expects a MySQL connection with the credentials defined in `config.py`.
- Email delivery requires valid SMTP credentials.
- Razorpay keys should be replaced with your own test or live keys.

## License

This project is for educational and demonstration purposes.
