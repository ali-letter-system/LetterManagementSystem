from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Letter

# به جای CustomUser از get_user_model استفاده می‌کنیم
User = get_user_model()


class LetterSerializer(serializers.ModelSerializer):
    # فیلدهای فقط خواندنی برای نمایش اطلاعات کاربر
    sender_username = serializers.CharField(source='sender.username', read_only=True)
    receiver_username = serializers.CharField(source='receiver.username', read_only=True)
    
    class Meta:
        model = Letter
        fields = [
            'id',
            'subject',
            'body',
            'sender',
            'sender_username',
            'receiver',
            'receiver_username',
            'status',
            'attachment',
            'created_at',
            'sent_at',
            'read_at',
        ]
        read_only_fields = ['sender', 'created_at', 'sent_at', 'read_at']
    
    def validate(self, data):
        """اعتبارسنجی داده‌ها"""
        # اطمینان از اینکه فرستنده و گیرنده یکی نباشند
        request = self.context.get('request')
        if request and data.get('receiver') == request.user:
            raise serializers.ValidationError(
                "شما نمی‌توانید برای خودتان نامه ارسال کنید."
            )
        return data
