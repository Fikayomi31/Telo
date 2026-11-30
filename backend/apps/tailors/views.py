from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated

from .models import TailorProfile
from .serializers import TailorProfileSerializer
from .permissions import IsTailor


class TailorProfileView(generics.CreateAPIView):
    queryset = TailorProfile.objects.all()
    serializer_class = TailorProfileSerializer
    permission_classes = [IsAuthenticated, IsTailor]

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

class TailorProfileDetailView(generics.RetrieveUpdateAPIView):
    serializer_class = TailorProfileSerializer
    permission_classes = [IsAuthenticated, IsTailor]

    def get_queryset(self):
        return TailorProfile.objects.filter(owner=self.request.user)
