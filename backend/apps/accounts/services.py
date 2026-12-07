import secrets
from datetime import timedelta

from django.utils import timezone
from django.contrib.auth.hashers import make_password

from .models import EmailVerificationToken

OTP_EXPIRY_MINUTES = 5
OTP_RESEND_COOLDOWN_SECONDS = 60
OTP_MAX_ATTEMPTS = 5
OTP_MAX_SENDS_PER_DAY = 5


def generate_email_otp(user):
    now = timezone.now()

    recent_codes = EmailVerificationToken.objects.filter(
        user=user,
        created_at__gte=now - timedelta(days=1)
    )

    if recent_codes.count() >= OTP_MAX_SENDS_PER_DAY:
        raise ValueError("Maximum OTP sends per day reached.")

    latest_code = EmailVerificationToken.objects.filter(
        user=user,
    ).order_by("-created_at").first()

    if latest_code:
        elapsed = (now - latest_code.created_at).total_seconds()

        if elapsed < OTP_RESEND_COOLDOWN_SECONDS:
            raise ValueError("Please wait before requesting a new OTP.")

    EmailVerificationToken.objects.filter(
        user=user,
        is_used=False,
    ).update(is_used=True)


    otp = f"{secrets.randbelow(1_000_000):06d}"
    verification = EmailVerificationToken.objects.create(
        user=user,
        email=user.email,
        token=make_password(otp),
        expired_at=now + timedelta(minutes=OTP_EXPIRY_MINUTES)
    )

    return otp, verification


def verify_email_otp(user, otp):
    from django.contrib.auth.hashers import check_password

    verification = EmailVerificationToken.objects.filter(
        user=user,
        is_used=False,
    ).order_by("-created_at").first()

    if verification is None:
        raise ValueError("No OTP found. Please request a new one.")

    if verification.email.lower() != user.email.lower():
        verification.is_used = True
        verification.save(update_fields=["is_used"])
        return False, "Email mismatch. Please request a new OTP."

    if timezone.now() >= verification.expired_at:
        verification.is_used = True
        verification.save(update_fields=["is_used"])
        return False, "OTP has expired. Please request a new one."

    if verification.attempts >= OTP_MAX_ATTEMPTS:
        verification.is_used = True
        verification.save(update_fields=["is_used"])
        return False, "Maximum OTP attempts exceeded. Please request a new one."

    if not check_password(otp, verification.token):
        verification.attempts += 1

        if verification.attempts >= OTP_MAX_ATTEMPTS:
            verification.is_used = True

        verification.save(update_fields=["attempts", "is_used"])
        return False, "Invalid OTP. Please try again."

    # Mark as used and save the verification record
    verification.is_used = True
    verification.save(update_fields=["is_used"])

    # Verify user email
    user.email_verified = True
    user.save(update_fields=["email_verified"])

    EmailVerificationToken.objects.filter(
        user=user,
        is_used=False,
    ).update(is_used=True)

    return True, "Email verified successfully."

    