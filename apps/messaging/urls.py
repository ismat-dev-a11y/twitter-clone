from django.urls import path
from .views import * 

urlpatterns = [
    path('conversation/list/create', ConversationCreateView.as_view()),
    path('message/create/list', MessageCreateView.as_view()),
    path('messages/<int:message_id>/read/', MessageReadMarkView.as_view()),
    path('messages/<int:pk>/delete', MessageDeleteView.as_view())
]
