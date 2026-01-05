from django.urls import path, include
from .views import *
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r'commentmedia', CommentMediaView)

urlpatterns = [
    path('comment/list/create/', CommentListCreateView.as_view()),
    path('comment/like/<int:comment_id>/', CommentLikeView.as_view()),
    path('', include(router.urls))
    
]
