from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import *

router = DefaultRouter()
router.register(r'tweetmedia', TweetViewSet)

urlpatterns = [
    path('tweet/create/list', TweetListCreateView.as_view()),
    path('update/delete/<int:pk>/', TweeRetrieveUpdateDestroyAPIView.as_view()),
    # tweed media
    path('', include(router.urls)),
    path('update/delete/<int:pk>/', TweetMediaUpdateDelete.as_view()),
    path('like/toggle/<int:tweet_id>/', LikeCreateView.as_view()),
    
]
