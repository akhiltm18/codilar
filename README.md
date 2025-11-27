# Codilar Authentication System

A modern Django web application featuring OTP-based email authentication with a beautiful red and white neon design using Tailwind CSS.

## Features

- 🔐 **Secure OTP Authentication** - Email-based one-time password login
- 📧 **Django SMTP Integration** - Send OTP codes via email
- 🎨 **Modern Neon Design** - Beautiful red/white neon-themed UI with Tailwind CSS
- 🔒 **Session-Based Auth** - Secure session management
- ⚡ **Fast & Responsive** - Optimized for performance
- 🏗️ **Clean Architecture** - Service layer pattern with proper separation of concerns
- 📝 **Type Hints** - Full type annotations for better code quality
- 🔧 **Environment Variables** - Secure configuration with django-environ

## Tech Stack

- **Backend**: Django 4.2.7
- **Frontend**: Tailwind CSS (CDN)
- **Email**: Django SMTP Backend
- **Database**: SQLite (default, easily switchable)
- **Configuration**: django-environ

## Project Structure

```
codilar/
├── authentication/          # Authentication app
│   ├── migrations/         # Database migrations
│   ├── admin.py           # Admin configuration
│   ├── apps.py            # App configuration
│   ├── middleware.py      # Custom authentication middleware
│   ├── models.py          # OTP model
│   ├── services.py        # Business logic layer
│   ├── urls.py            # URL routing
│   └── views.py           # View controllers
├── codilar/                # Project settings
│   ├── settings.py        # Django settings
│   ├── urls.py            # Main URL configuration
│   └── wsgi.py            # WSGI configuration
├── templates/              # HTML templates
│   ├── base.html          # Base template with neon design
│   └── authentication/
│       ├── login.html     # Login page
│       └── home.html      # Home page
├── static/                 # Static files
├── .env.example           # Environment variables example
├── .gitignore             # Git ignore rules
├── requirements.txt       # Python dependencies
└── manage.py              # Django management script
```

## Installation

### Prerequisites

- Python 3.10.12 or higher
- pip (Python package manager)
- Virtual environment (recommended)

### Step 1: Clone or Navigate to Project

```bash
cd /home/codilar/akhi
```

### Step 2: Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate  # On Linux/Mac
# or
venv\Scripts\activate  # On Windows
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables

Create a `.env` file in the project root:

```bash
cp .env.example .env
```

Edit `.env` with your configuration:

```env
# Django Settings
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# Email Configuration (Gmail Example)
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password

# OTP Configuration
OTP_EXPIRY_MINUTES=10
```

#### Gmail Setup (Recommended)

1. Go to your Google Account settings
2. Enable 2-Factor Authentication
3. Generate an App Password:
   - Go to Security → 2-Step Verification → App passwords
   - Select "Mail" and "Other (Custom name)"
   - Copy the generated 16-character password
4. Use this App Password in `EMAIL_HOST_PASSWORD`

### Step 5: Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 6: Create Superuser (Optional)

```bash
python manage.py createsuperuser
```

### Step 7: Run Development Server

```bash
python manage.py runserver
```

Visit `http://localhost:8000` in your browser.

## Usage

### Login Flow

1. **Enter Email**: Navigate to the login page and enter your email address
2. **Receive OTP**: Check your email inbox for a 6-digit OTP code
3. **Verify OTP**: Enter the OTP code to complete authentication
4. **Access Home**: You'll be redirected to the secure home page

### OTP Details

- **Length**: 6 digits
- **Expiry**: 10 minutes (configurable)
- **One-time use**: Each OTP can only be used once
- **Auto-invalidation**: Previous unused OTPs are invalidated when requesting a new one

### Session Management

- Sessions are stored in the database
- Session duration: 24 hours
- Secure cookies in production
- Automatic logout on session expiry

## Development

### Running Tests

```bash
python manage.py test authentication
```

### Creating Migrations

```bash
python manage.py makemigrations authentication
python manage.py migrate
```

### Accessing Admin Panel

1. Create a superuser (if not already done)
2. Visit `http://localhost:8000/admin/`
3. View OTP logs and manage data

## Configuration

### Email Backends

**Development (Console)**:
```python
EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
```

**Production (SMTP)**:
```python
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
```

### Security Settings

For production deployment:

1. Set `DEBUG=False`
2. Update `SECRET_KEY` with a strong random key
3. Configure `ALLOWED_HOSTS` properly
4. Enable HTTPS
5. Set `SESSION_COOKIE_SECURE=True`

## Code Standards

This project follows Django and Python best practices:

- **PEP 8** compliance for code style
- **Type hints** for all functions
- **Docstrings** for all public methods
- **Service layer** for business logic
- **Separation of concerns** (models, views, services)
- **DRY principle** (Don't Repeat Yourself)
- **Security first** approach

## Architecture

### Service Layer Pattern

Business logic is separated into service classes:

```python
# services.py
class OTPService:
    @staticmethod
    def create_otp(email: str) -> OTP:
        # Business logic here
        pass
```

### Middleware

Custom middleware for session-based authentication:

```python
# middleware.py
class SessionAuthenticationMiddleware:
    # Handles authentication checks
    pass
```

## Troubleshooting

### Email Not Sending

1. Check your `.env` configuration
2. Verify Gmail App Password is correct
3. Ensure 2FA is enabled on Gmail
4. Check spam folder
5. Use console backend for testing:
   ```
   EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
   ```

### OTP Expired

- Default expiry is 10 minutes
- Request a new OTP
- Adjust `OTP_EXPIRY_MINUTES` in `.env` if needed

### Session Issues

- Clear browser cookies
- Check database for session table
- Verify middleware order in settings

## Production Deployment

### Checklist

- [ ] Set `DEBUG=False`
- [ ] Configure proper `SECRET_KEY`
- [ ] Set up production database (PostgreSQL recommended)
- [ ] Configure static files serving
- [ ] Set up HTTPS/SSL
- [ ] Configure proper `ALLOWED_HOSTS`
- [ ] Set up logging
- [ ] Configure email backend
- [ ] Enable security middleware
- [ ] Set secure cookie flags

### Recommended Stack

- **Web Server**: Gunicorn (included in requirements)
- **Reverse Proxy**: Nginx
- **Database**: PostgreSQL
- **Static Files**: WhiteNoise or CDN

## License

This project is created for Codilar.

## Support

For issues or questions, please contact the development team.

---

**Built with ❤️ using Django & Tailwind CSS**
