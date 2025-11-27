"""Admin configuration for authentication app."""
from django.contrib import admin
from authentication.models import OTP


@admin.register(OTP)
class OTPAdmin(admin.ModelAdmin):
    """Admin interface for OTP model."""

    list_display = ['email', 'otp_code', 'created_at', 'is_used', 'is_valid_display']
    list_filter = ['is_used', 'created_at']
    search_fields = ['email', 'otp_code']
    readonly_fields = ['created_at', 'otp_code', 'email', 'ip_address']
    ordering = ['-created_at']

    def is_valid_display(self, obj: OTP) -> bool:
        """Display whether OTP is currently valid."""
        return obj.is_valid()

    is_valid_display.short_description = 'Valid'
    is_valid_display.boolean = True

    def has_add_permission(self, request):
        """Disable manual OTP creation in admin."""
        return False

    def has_change_permission(self, request, obj=None):
        """Make OTP read-only in admin."""
        return False
