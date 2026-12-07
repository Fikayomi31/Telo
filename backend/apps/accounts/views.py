from rest_framework import generics
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.generics import RetrieveAPIView

from django.core.mail import send_mail

from .services import generate_email_otp, verify_email_otp
from .serializers import TailorRegistrationSerializer, TailorLoginSerializer, TailorProfileSerializer, EmailVerificationSerializer


class TailorRegistrationView(generics.CreateAPIView):
    serializer_class = TailorRegistrationSerializer
    permission_classes = [AllowAny]

class TailorLoginView(generics.GenericAPIView):
    serializer_class = TailorLoginSerializer
    permission_classes = [AllowAny]

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        return Response(serializer.validated_data, status=status.HTTP_200_OK)

class TailorProfileView(RetrieveAPIView):
    serializer_class = TailorProfileSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        return self.request.user
    

class SendEmailVerificationView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, *args, **kwargs):
        user = request.user

        if user.email_verified:
            return Response({
                "detail": "Email already verified."
            }, status=status.HTTP_400_BAD_REQUEST)

        if not user.email:
            return Response({
                "detail": "User does not have an email address."
            }, status=status.HTTP_400_BAD_REQUEST)

        try:
            otp, verification = generate_email_otp(user)

        except ValueError as e:
            return Response({
                "detail": str(e)
            }, status=status.HTTP_429_TOO_MANY_REQUESTS)

        try:
            send = send_mail(
                message=(
                    f"Hello {user.first_name} or {user.username},\n\n"
                    f"Your OTP for email verification is: {otp}\n\n"
                    f"This OTP will expire in 5 minutes.\n\n"
                    f"Do not share this OTP with anyone.\n\n"
                    f"If you did not request this, please ignore this email."
                ),
                from_email=None,
                recipient_list=[user.email],
                fail_silently=False,
            )

            if send != 1:
                raise RuntimeError("Failed to send email. Please try again later.")
        except Exception:
            verification.is_used = True
            verification.save(update_fields=["is_used"])

            return Response({
                "detail": "Failed to send email. Please try again later."
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

        return Response({
            "detail": "OTP sent to your email address."
        }, status=status.HTTP_200_OK)


class VerifiedEmailView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = EmailVerificationSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        success, message = verify_email_otp(
            user=request.user,
            otp=serializer.validated_data["otp"]
        )

        if not success:
            return Response({
                "detail": message
            }, status=status.HTTP_400_BAD_REQUEST)

        return Response({
            "detail": message,
            "email_verified": request.user.email_verified
        }, status=status.HTTP_200_OK)