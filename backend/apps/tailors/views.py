
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.parsers import MultiPartParser, FormParser, JSONParser
from django.shortcuts import get_object_or_404

from .models import TailorProfile
from .serializers import TailorProfileSerializer
from .permissions import IsTailor


class TailorProfileDetailView(generics.RetrieveUpdateAPIView):
    serializer_class = TailorProfileSerializer
    permission_classes = [IsAuthenticated, IsTailor]
    parser_classes = [MultiPartParser, FormParser, JSONParser]

    def get_object(self):
        return get_object_or_404(
            TailorProfile,
            owner=self.request.user
        )
