from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import ArchivedLetter
from .serializers import ArchivedLetterSerializer, ArchiveLetterSerializer

class ArchivedLetterListView(generics.ListAPIView):
    serializer_class = ArchivedLetterSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return ArchivedLetter.objects.filter(archived_by=self.request.user)


class ArchiveLetterView(generics.CreateAPIView):
    serializer_class = ArchiveLetterSerializer
    permission_classes = [IsAuthenticated]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        archived_letter = serializer.save()
        return Response({
            'message': 'نامه با موفقیت بایگانی شد',
            'archived_letter': ArchivedLetterSerializer(archived_letter).data
        }, status=status.HTTP_201_CREATED)


class ArchivedLetterDetailView(generics.RetrieveDestroyAPIView):
    serializer_class = ArchivedLetterSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return ArchivedLetter.objects.filter(archived_by=self.request.user)
