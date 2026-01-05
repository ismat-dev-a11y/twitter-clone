from django.shortcuts import render
from rest_framework import generics, viewsets, status
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.db.models import Q
from rest_framework.views import APIView
from rest_framework.response import Response


# local
from .serialiers import TweetSerializers, TweetMediaSerializers, LikeSerializers
from .models import Tweet, TweetMedia, Like
from .permissions import IsOwnerOrReadonly

class TweetListCreateView(generics.ListCreateAPIView):
    serializer_class = TweetSerializers
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        return Tweet.objects.filter(
            Q(user=user) | Q(retweet_of__user=user)
        ).select_related('user', 'retweet_of__user').prefetch_related('likes', 'comments')
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
    
class TweeRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Tweet.objects.all()
    serializer_class = TweetSerializers
    permission_classes = [AllowAny]

# Tweet media
class TweetViewSet(viewsets.ModelViewSet):
    queryset = TweetMedia.objects.all()
    serializer_class = TweetMediaSerializers
    permission_classes = [IsAuthenticated]

class TweetMediaUpdateDelete(generics.RetrieveUpdateDestroyAPIView):
    queryset = TweetMedia.objects.all()
    serializer_class = TweetMediaSerializers
    permission_classes = [IsAuthenticated]

# Like 
class LikeCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, tweet_id, *args, **kwargs):
        user = request.user
        try:
            tweet = Tweet.objects.get(pk=tweet_id)
        except Tweet.DoesNotExist:
            return Response({'error': 'Tweet not found'}, status=status.HTTP_400_BAD_REQUEST)
        like, created = Like.objects.get_or_create(
            user=user,
            tweet=tweet
        )
        if not created:
            like.delete()
            return Response({'liked': False, 'tweet_id': tweet.id}, status=status.HTTP_200_OK)
        return Response({'liked': True, 'tweed_id': tweet.id}, status=status.HTTP_201_CREATED)
