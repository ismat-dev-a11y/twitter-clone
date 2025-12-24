from django.shortcuts import render
from rest_framework import generics, viewsets
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.db.models import Q

# local
from .serialiers import TweetSerializers, TweetMediaSerializers, LikeSerializers
from .models import Tweet, TweetMedia, Like
from .permissions import IsOwnerOrReadonly

class TweetListCreateView(generics.ListCreateAPIView):
    serializer_class = TweetSerializers
    permission_classes = [IsAuthenticated, IsOwnerOrReadonly]

    def get_queryset(self):
        user = self.request.user
        return Tweet.objects.filter(
            Q(user=user) | Q(retweet_of__user=user)
        ).select_related('user', 'retweet_of')
    
class TweeRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Tweet.objects.all()
    serializer_class = TweetSerializers
    permission_classes = [AllowAny]

# Tweet media
class TweetViewSet(viewsets.ModelViewSet):
    queryset = Tweet.objects.all()
    serializer_class = TweetSerializers
    permission_classes = [IsAuthenticated]

class TweetMediaUpdateDelete(generics.RetrieveUpdateDestroyAPIView):
    queryset = Tweet.objects.all()
    serializer_class = TweetMediaSerializers
    permission_classes = [IsAuthenticated]
