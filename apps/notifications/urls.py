from django.urls import path
from .views import *

urlpatterns = [
    path('notification/create/list', NotificationCreateView.as_view()),
    path('mark/read/<int:pk>/', MarkNotificationReadView.as_view()),
]