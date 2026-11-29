from rest_framework import serializers

from .models import VendorProfile


class VendorProfileSerializer(serializers.ModelSerializer):

    class Meta:
        model = VendorProfile
        fields = [
            "id",
            "business_name",
            "description",
            "business_email",
            "business_number",
            "logo",
            "verification_status",
            "is_active",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "verification_status", "is_active", "created_at", "updated_at"]

    def validate(self, attrs):
        request = self.context.get("request")

        # Prevent a Vendor from creating more than one vendor profile

        if (self.instance is None
            and request
            and VendorProfile.objects.filter(owner=request.user).exists()
        ):
            raise serializers.ValidationError("You already have a vendor profile.")

        return attrs
