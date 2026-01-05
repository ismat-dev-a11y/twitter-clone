from rest_framework import serializers
from .models import Conversation, Message

class ConversationSerializers(serializers.ModelSerializer):
    unread_count = serializers.IntegerField(read_only=True)
    class Meta:
        model = Conversation
        fields = ['id', 'user1', 'user2', 'unread_count']
        read_only_fields = ['id']

class MessageSerailizers(serializers.ModelSerializer):
    sender = serializers.ReadOnlyField(source='sender.id')
    class Meta:
        model = Message
        fields = ['conversation', 'sender', 'text', 'is_read', 'sender_deleted', 'receiver_deleted']
        read_only_fields = ['id', 'sender', 'is_read', 'created_at']