from django.shortcuts import render
from rest_framework import generics, viewsets, status
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.views import APIView
from rest_framework.response import Response
from django.db.models import Q
# local
from .serializers import CommentLikeSerializers, CommentSeraizers, CommentMediaSerializers
from .models import Comment, CommentLike, CommentMedia

class CommentListCreateView(generics.ListCreateAPIView):
    serializer_class = CommentSeraizers
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        return Comment.objects.filter(Q(user=user)).select_related('user', 'parent')
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class CommentLikeView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, comment_id):
        user = request.user
        try:
            comment = Comment.objects.get(pk=comment_id)
        except Comment.DoesNotExist:
            return Response({'error': 'Comment not found'}, status=status.HTTP_404_NOT_FOUND)
        like, created = CommentLike.objects.get_or_create(
            user=user,
            comment=comment
        )
        if not created:
            like.delete()
            return Response({'liked': False, 'commend_id': comment.id}, status=status.HTTP_200_OK)
        return Response({'liked': True, 'cooment_id': comment.id}, status=status.HTTP_201_CREATED)

# comment media
class CommentMediaView(viewsets.ModelViewSet):
    queryset = CommentMedia.objects.all()
    serializer_class = CommentMediaSerializers
    permission_classes = [IsAuthenticated]

class CommentDestroyUpdateView(generics.RetrieveUpdateDestroyAPIView):
    queryset = CommentMedia.objects.all()
    serializer_class = CommentMediaSerializers
    permission_classes = [IsAuthenticated]