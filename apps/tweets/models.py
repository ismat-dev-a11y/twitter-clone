# tweets/models.py
from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()


class Tweet(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE,related_name='tweets')

    content = models.TextField(max_length=280)
    parent = models.ForeignKey('self',null=True,blank=True,on_delete=models.CASCADE,related_name='comments')

    retweet_of = models.ForeignKey('self',null=True,blank=True,on_delete=models.SET_NULL,related_name='retweets')

    quote_of = models.ForeignKey('self',null=True,blank=True,on_delete=models.SET_NULL,related_name='quotes')

    like_count = models.PositiveIntegerField(default=0)
    comment_count = models.PositiveIntegerField(default=0)
    retweet_count = models.PositiveIntegerField(default=0)
    is_deleted = models.BooleanField(default=False)
    is_hidden = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Tweet #{self.id} by {self.user}"

class TweetMedia(models.Model):
    tweet = models.ForeignKey(Tweet,on_delete=models.CASCADE,related_name='media')
    file = models.FileField(upload_to='tweets/')
    media_type = models.CharField(max_length=10,choices=[('image', 'Image'),('video', 'Video'),('gif', 'GIF'),])


class Like(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    tweet = models.ForeignKey(Tweet,on_delete=models.CASCADE,related_name='likes')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'tweet')

    