from rest_framework import serializers

from .models import TailorProfile


class TailorProfileSerializer(serializers.ModelSerializer):

    class Meta:
        model = TailorProfile
        fields = [
            "id",
            "business_name",
            "description",
            "business_email",
            "business_phone",
            "logo",
            "verification_status",
            "is_active",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "verification_status", "is_active", "created_at", "updated_at"]

    def validate(self, attrs):
        request = self.context.get("request")

        # Prevent a Tailor from creating more than one tailor profile

        if (self.instance is None
            and request
            and TailorProfile.objects.filter(owner=request.user).exists()
        ):
            raise serializers.ValidationError("You already have a vendor profile.")

        return attrs
