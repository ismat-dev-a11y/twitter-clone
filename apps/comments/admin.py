from django.contrib import admin
from .models import Comment, CommentLike, CommentMedia

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display=['user', 'tweet', 'parent']

@admin.register(CommentLike)
class CommentLikeAdmin(admin.ModelAdmin):
    list_display=['user', 'comment']

@admin.register(CommentMedia)
class CommentMediaAdmin(admin.ModelAdmin):
    list_display=['comment', 'file']