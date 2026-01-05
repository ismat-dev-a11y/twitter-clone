from django.shortcuts import render
from rest_framework import generics
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView

# local
from .serializers import NotificationSerializers
from .models import Notification
from apps.messaging.pagination import CustomPageNumberPagination

class NotificationCreateView(generics.ListCreateAPIView):
    queryset = Notification.objects.all()
    serializer_class = NotificationSerializers
    permission_classes = [IsAuthenticated]
    pagination_class = CustomPageNumberPagination


class MarkNotificationReadView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, pk):
        try:
            notif = Notification.objects.get(pk=pk)
            notif.is_read = True
            notif.save()
            return Response({'status': 'OK'}, status=200)
        except Notification.DoesNotExist:
            return Response({'error': 'Not Found'}, status=404) 