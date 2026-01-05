from django.shortcuts import render
from rest_framework import generics, status
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from apps.accounts.models import CustomUser
from rest_framework.response import Response
from django.utils import timezone
from django.db.models import Q
# local
from .serializers import *
from .models import *
from .pagination import CustomPageNumberPagination
from .utilis import annotate_unread_count

class ConversationCreateView(generics.ListCreateAPIView):
    queryset = Conversation.objects.all()
    serializer_class = ConversationSerializers
    permission_classes = [IsAuthenticated]
    pagination_class = CustomPageNumberPagination

    def get_queryset(self):
        user = self.request.user
        conversations = Conversation.objects.filter(Q(user1=user) | Q(user2=user))
        conversations = annotate_unread_count(user, conversations)
        return conversations
    
    def perform_create(self, serializer):
        user1 = self.request.user
        user2_id = self.request.data.get('user2')
        user2 = CustomUser.objects.get(pk=user2_id)
        if user1.id > user2.id:
            user1, user2 = user2, user1
        serializer.save(user1=user1, user2=user2)

class MessageCreateView(generics.ListCreateAPIView):
    queryset = Message.objects.all()
    serializer_class = MessageSerailizers
    permission_classes = [IsAuthenticated]
    def perform_create(self, serializer):
        serializer.save(sender=self.request.user)

# read message
class MessageReadMarkView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, message_id):
        user = request.user

        try:
            message = Message.objects.get(id=message_id)
        except Message.DoesNotExist:
            return Response({'error', 'Message not found'}, status=status.HTTP_404_NOT_FOUND)
        
        if message.sender == user:
            return Response({'error': 'You cannot mark your own message as read'}, status=status.HTTP_403_FORBIDDEN)
        
        message.is_read = True
        message.save()
        return Response({'message_id': message.id, 'is_read': True}, status=status.HTTP_200_OK)

# delete
class MessageDeleteView(APIView):
    permission_classes = [IsAuthenticated]

    def delete(self, request, pk):
        try:
            message = Message.objects.get(pk=pk)
        except Message.DoesNotExist:
            return Response({'error': 'Message not found'}, status=404)
        if request.user == message.sender:
            message.sender_deleted = True
            message.sender_deleted_at = timezone.now()
        elif request.user == message.conversation.user1 or request.user == message.conversation.user2:
            message.receiver_deleted = True
            message.receiver_deleted_at = timezone.now()
        else:
            return Response({'error': 'Permission denied'}, status=status.HTTP_403_FORBIDDEN)
        message.save()
        return Response({"deleted": True}, status=status.HTTP_200_OK)