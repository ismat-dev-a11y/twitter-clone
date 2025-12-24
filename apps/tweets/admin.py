from django.contrib import admin

from .models import Like, Tweet, TweetMedia

@admin.register(Tweet)
class TweetMediaAdmin(admin.ModelAdmin):
    list_display=['user', 'content']

@admin.register(TweetMedia)
class TweetMedia(admin.ModelAdmin):
    list_display=['tweet', 'file']

@admin.register(Like)
class LikeAdmin(admin.ModelAdmin):
    list_display=['user', 'tweet']