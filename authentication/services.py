"""Service layer for authentication business logic."""
import random
import logging
from typing import Optional, Tuple
from django.core.mail import send_mail
from django.conf import settings
from django.template.loader import render_to_string
from django.utils.html import strip_tags

from authentication.models import OTP

logger = logging.getLogger(__name__)


class OTPService:
    """Service class for OTP-related operations."""

    @staticmethod
    def generate_otp_code() -> str:
        """
        Generate a 6-digit OTP code.

        Returns:
            str: 6-digit OTP code.
        """
        return ''.join([str(random.randint(0, 9)) for _ in range(6)])

    @staticmethod
    def create_otp(email: str, ip_address: Optional[str] = None) -> OTP:
        """
        Create a new OTP for the given email.

        Args:
            email: Email address to create OTP for.
            ip_address: Optional IP address of the requester.

        Returns:
            OTP: Created OTP instance.
        """
        # Invalidate any existing unused OTPs for this email
        OTP.objects.filter(email=email, is_used=False).update(is_used=True)

        # Generate new OTP
        otp_code = OTPService.generate_otp_code()
        otp = OTP.objects.create(
            email=email,
            otp_code=otp_code,
            ip_address=ip_address
        )

        logger.info(f"OTP created for email: {email}")
        return otp

    @staticmethod
    def send_otp_email(email: str, otp_code: str) -> bool:
        """
        Send OTP via email.

        Args:
            email: Recipient email address.
            otp_code: OTP code to send.

        Returns:
            bool: True if email sent successfully, False otherwise.
        """
        try:
            subject = 'Your Login OTP'
            
            # Create HTML message
            html_message = f"""
            <html>
                <body style="font-family: Arial, sans-serif; padding: 20px;">
                    <div style="max-width: 600px; margin: 0 auto;">
                        <h2 style="color: #dc2626;">Your Login OTP</h2>
                        <p>Use the following OTP to complete your login:</p>
                        <div style="background-color: #fee2e2; padding: 20px; border-radius: 8px; text-align: center; margin: 20px 0;">
                            <h1 style="color: #dc2626; font-size: 36px; letter-spacing: 8px; margin: 0;">{otp_code}</h1>
                        </div>
                        <p style="color: #666;">This OTP will expire in {settings.OTP_EXPIRY_MINUTES} minutes.</p>
                        <p style="color: #666; font-size: 12px;">If you didn't request this OTP, please ignore this email.</p>
                    </div>
                </body>
            </html>
            """
            
            plain_message = f"""
            Your Login OTP
            
            Use the following OTP to complete your login: {otp_code}
            
            This OTP will expire in {settings.OTP_EXPIRY_MINUTES} minutes.
            
            If you didn't request this OTP, please ignore this email.
            """

            send_mail(
                subject=subject,
                message=plain_message,
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[email],
                html_message=html_message,
                fail_silently=False,
            )

            logger.info(f"OTP email sent successfully to: {email}")
            return True

        except Exception as e:
            logger.error(f"Failed to send OTP email to {email}: {str(e)}")
            return False

    @staticmethod
    def verify_otp(email: str, otp_code: str) -> Tuple[bool, Optional[str]]:
        """
        Verify OTP for the given email.

        Args:
            email: Email address to verify OTP for.
            otp_code: OTP code to verify.

        Returns:
            Tuple[bool, Optional[str]]: (success, error_message)
        """
        try:
            otp = OTP.objects.filter(
                email=email,
                otp_code=otp_code,
                is_used=False
            ).order_by('-created_at').first()

            if not otp:
                return False, "Invalid OTP code."

            if not otp.is_valid():
                return False, "OTP has expired. Please request a new one."

            # Mark OTP as used
            otp.mark_as_used()
            logger.info(f"OTP verified successfully for email: {email}")
            return True, None

        except Exception as e:
            logger.error(f"Error verifying OTP for {email}: {str(e)}")
            return False, "An error occurred. Please try again."
