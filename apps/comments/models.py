from django.db import models
from django.contrib.auth import get_user_model
from apps.tweets.models import Tweet

User = get_user_model()


class Comment(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE,related_name='comments')

    tweet = models.ForeignKey(Tweet,on_delete=models.CASCADE,related_name='comments_tweets')

    parent = models.ForeignKey('self',null=True,blank=True,on_delete=models.CASCADE,related_name='replies')

    content = models.TextField(max_length=280)

    like_count = models.PositiveIntegerField(default=0)
    reply_count = models.PositiveIntegerField(default=0)

    is_deleted = models.BooleanField(default=False)
    is_hidden = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['created_at']

    def __str__(self):
        return f"Comment #{self.id} on Tweet #{self.tweet.id}"

class CommentLike(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    comment = models.ForeignKey(Comment,on_delete=models.CASCADE,related_name='likes')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'comment')

class CommentMedia(models.Model):
    comment = models.ForeignKey(Comment,on_delete=models.CASCADE,related_name='media')
    file = models.FileField(upload_to='comments/')
    media_type = models.CharField(max_length=10,choices=[('image', 'Image'),('video', 'Video'),('gif', 'GIF'),])
