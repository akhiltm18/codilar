"""Views for authentication app."""
import logging
from typing import Any, Dict

from django.contrib import messages
from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect, render
from django.views.decorators.http import require_http_methods

from authentication.services import OTPService

logger = logging.getLogger(__name__)


def get_client_ip(request: HttpRequest) -> str:
    """
    Get client IP address from request.

    Args:
        request: Django HTTP request object.

    Returns:
        str: Client IP address.
    """
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')
    return ip


@require_http_methods(["GET", "POST"])
def login_view(request: HttpRequest) -> HttpResponse:
    """
    Handle login page - email submission and OTP verification.

    Args:
        request: Django HTTP request object.

    Returns:
        HttpResponse: Rendered login page or redirect.
    """
    # Redirect if already authenticated
    if request.session.get('authenticated', False):
        return redirect('home')

    if request.method == 'POST':
        action = request.POST.get('action')

        if action == 'send_otp':
            email = request.POST.get('email', '').strip().lower()

            if not email:
                messages.error(request, 'Please enter your email address.')
                return render(request, 'authentication/login.html')

            # Create and send OTP
            try:
                ip_address = get_client_ip(request)
                otp = OTPService.create_otp(email, ip_address)
                
                if OTPService.send_otp_email(email, otp.otp_code):
                    # Store email in session for OTP verification
                    request.session['otp_email'] = email
                    messages.success(
                        request,
                        f'OTP has been sent to {email}. Please check your inbox.'
                    )
                    return render(request, 'authentication/login.html', {
                        'show_otp_form': True,
                        'email': email
                    })
                else:
                    messages.error(
                        request,
                        'Failed to send OTP. Please try again later.'
                    )
            except Exception as e:
                logger.error(f"Error sending OTP: {str(e)}")
                messages.error(request, 'An error occurred. Please try again.')

        elif action == 'verify_otp':
            email = request.session.get('otp_email')
            otp_code = request.POST.get('otp_code', '').strip()

            if not email:
                messages.error(request, 'Session expired. Please start again.')
                return redirect('login')

            if not otp_code:
                messages.error(request, 'Please enter the OTP code.')
                return render(request, 'authentication/login.html', {
                    'show_otp_form': True,
                    'email': email
                })

            # Verify OTP
            success, error_message = OTPService.verify_otp(email, otp_code)

            if success:
                # Set session as authenticated
                request.session['authenticated'] = True
                request.session['user_email'] = email
                
                # Clear OTP email from session
                if 'otp_email' in request.session:
                    del request.session['otp_email']

                messages.success(request, 'Login successful!')
                return redirect('home')
            else:
                messages.error(request, error_message)
                return render(request, 'authentication/login.html', {
                    'show_otp_form': True,
                    'email': email
                })

    return render(request, 'authentication/login.html')


@require_http_methods(["GET"])
def home_view(request: HttpRequest) -> HttpResponse:
    """
    Display home page for authenticated users.

    Args:
        request: Django HTTP request object.

    Returns:
        HttpResponse: Rendered home page.
    """
    # Check if user is authenticated via session
    if not request.session.get('authenticated', False):
        return redirect('login')
    
    # Sample software data - replace with your actual data source
    software_list = [
        {
            'name': 'Visual Studio Code',
            'description': 'Code editing redefined',
            'version': '1.85.1',
            'size': '85.2 MB',
            'os': ['windows', 'mac', 'linux'],
            'download_url': 'https://code.visualstudio.com/download',
            'notes': 'Latest stable version',
            'published': '2023-12-06'
        },
        {
            'name': 'Docker Desktop',
            'description': 'Containerization platform',
            'version': '4.25.0',
            'size': '1.2 GB',
            'os': ['windows', 'mac'],
            'download_url': 'https://www.docker.com/products/docker-desktop/',
            'notes': 'Requires WSL2 on Windows',
            'published': '2023-12-05'
        },
        {
            'name': 'Postman',
            'description': 'API development environment',
            'version': '10.20.1',
            'size': '145 MB',
            'os': ['windows', 'mac', 'linux'],
            'download_url': 'https://www.postman.com/downloads/',
            'notes': 'Requires account for syncing',
            'published': '2023-12-01'
        }
    ]
    
    # Get selected OS from query params
    selected_os = request.GET.get('os', 'all')
    
    # Filter software list by OS if specified
    if selected_os and selected_os != 'all':
        software_list = [app for app in software_list if selected_os in app['os']]
    
    context: Dict[str, Any] = {
        'user_email': request.session.get('user_email', 'Guest'),
        'software_list': software_list,
        'selected_os': selected_os
    }
    return render(request, 'authentication/home.html', context)


@require_http_methods(["GET", "POST"])
def logout_view(request: HttpRequest) -> HttpResponse:
    """
    Handle user logout.

    Args:
        request: Django HTTP request object.

    Returns:
        HttpResponse: Redirect to login page.
    """
    # Clear session
    request.session.flush()
    messages.success(request, 'You have been logged out successfully.')
    return redirect('login')
