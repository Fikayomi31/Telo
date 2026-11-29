from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated

from .models import VendorProfile
from .serializers import VendorProfileSerializer
from .permissions import IsTailor


class VendorProfileView(generics.CreateAPIView):
    queryset = VendorProfile.objects.all()
    serializer_class = VendorProfileSerializer
    permission_classes = [IsAuthenticated, IsTailor]

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

class VendorProfileDetailView(generics.RetrieveUpdateAPIView):
    serializer_class = VendorProfileSerializer
    permission_classes = [IsAuthenticated, IsTailor]

    def get_queryset(self):
        return VendorProfile.objects.filter(owner=self.request.user)
