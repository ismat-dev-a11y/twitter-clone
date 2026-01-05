from django.db import models
from django.conf import settings
from django.utils import timezone
from apps.tweets.models import Tweet
from apps.messaging.models import Message

User = settings.AUTH_USER_MODEL

class Notification(models.Model):
    NOTIFICATION_TYPES = (
        ('like', 'Like'),
        ('retweet', 'Retweet'),
        ('reply', 'Reply'),
        ('follow', 'Follow'),
        ('dm', 'Direct Message'),
    )

    recipient = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='notifications'
    )
    sender = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='sent_notifications',
        null=True,  
        blank=True
    )
    type = models.CharField(max_length=20, choices=NOTIFICATION_TYPES)
    tweet = models.ForeignKey(
        Tweet,  
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )
    message = models.ForeignKey(
        Message, 
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.sender} -> {self.recipient} | {self.type}"
