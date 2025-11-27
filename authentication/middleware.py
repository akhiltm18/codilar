"""Custom middleware for authentication."""
from django.shortcuts import redirect
from django.urls import reverse
from django.http import HttpRequest, HttpResponse
from typing import Callable


class SessionAuthenticationMiddleware:
    """Middleware to check session-based authentication."""

    def __init__(self, get_response: Callable[[HttpRequest], HttpResponse]):
        """
        Initialize middleware.

        Args:
            get_response: Next middleware or view in the chain.
        """
        self.get_response = get_response

    def __call__(self, request: HttpRequest) -> HttpResponse:
        """
        Process request and check authentication.

        Args:
            request: Django HTTP request object.

        Returns:
            HttpResponse: Response from next middleware or view.
        """
        # Public paths that don't require authentication
        public_paths = [
            reverse('login'),
            '/admin/',
            '/static/',
        ]

        # Check if current path is public
        is_public = any(
            request.path.startswith(path) for path in public_paths
        )

        # If not public and not authenticated, redirect to login
        if not is_public and not request.session.get('authenticated', False):
            return redirect('login')

        response = self.get_response(request)
        return response
