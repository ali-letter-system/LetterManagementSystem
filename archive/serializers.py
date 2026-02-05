from rest_framework import serializers
from .models import ArchivedLetter
from letters.serializers import LetterSerializer
from accounts.serializers import UserSerializer

class ArchivedLetterSerializer(serializers.ModelSerializer):
    letter_detail = LetterSerializer(source='letter', read_only=True)
    archived_by_detail = UserSerializer(source='archived_by', read_only=True)
    
    class Meta:
        model = ArchivedLetter
        fields = [
            'id', 'letter', 'letter_detail', 'archived_by', 
            'archived_by_detail', 'archived_at'
        ]
        read_only_fields = ['id', 'archived_at']

class ArchiveLetterSerializer(serializers.Serializer):
    letter_id = serializers.IntegerField()
    
    def validate_letter_id(self, value):
        from letters.models import Letter
        try:
            letter = Letter.objects.get(id=value)
        except Letter.DoesNotExist:
            raise serializers.ValidationError("نامه یافت نشد")
        
        if ArchivedLetter.objects.filter(letter=letter).exists():
            raise serializers.ValidationError("این نامه قبلاً بایگانی شده است")
        
        return value
    
    def create(self, validated_data):
        from letters.models import Letter
        letter = Letter.objects.get(id=validated_data['letter_id'])
        archived_letter = ArchivedLetter.objects.create(
            letter=letter,
            archived_by=self.context['request'].user
        )
        return archived_letter
