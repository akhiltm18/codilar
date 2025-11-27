"""Models for authentication app."""
from django.db import models
from django.utils import timezone
from datetime import timedelta
from django.conf import settings


class OTP(models.Model):
    """Model to store OTP for email-based authentication."""

    email = models.EmailField(db_index=True)
    otp_code = models.CharField(max_length=6)
    created_at = models.DateTimeField(auto_now_add=True)
    is_used = models.BooleanField(default=False)
    ip_address = models.GenericIPAddressField(null=True, blank=True)

    class Meta:
        """Meta options for OTP model."""

        ordering = ['-created_at']
        verbose_name = 'OTP'
        verbose_name_plural = 'OTPs'
        indexes = [
            models.Index(fields=['email', '-created_at']),
        ]

    def __str__(self) -> str:
        """String representation of OTP."""
        return f"OTP for {self.email} - {self.otp_code}"

    def is_valid(self) -> bool:
        """
        Check if OTP is still valid.

        Returns:
            bool: True if OTP is valid and not expired, False otherwise.
        """
        if self.is_used:
            return False

        expiry_time = self.created_at + timedelta(
            minutes=settings.OTP_EXPIRY_MINUTES
        )
        return timezone.now() < expiry_time

    def mark_as_used(self) -> None:
        """Mark OTP as used."""
        self.is_used = True
        self.save(update_fields=['is_used'])
