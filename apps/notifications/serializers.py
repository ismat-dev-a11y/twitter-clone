from rest_framework import serializers
from .models import Notification

class NotificationSerializers(serializers.ModelSerializer):
    sender_username = serializers.CharField(source='sender.username', read_only=True)
    tweet_content = serializers.CharField(source='tweet.text', read_only=True)
    message_text = serializers.CharField(source='message.text', read_only=True)
    class Meta:
        model = Notification
        fields = ['id', 'recipient', 'sender', 'sender_username','type', 'tweet', 'tweet_content','message', 'message_text', 'is_read', 'created_at']
        read_only_fields = ['is_read', 'created_at']