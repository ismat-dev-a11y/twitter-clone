from rest_framework import serializers
from .models import Comment, CommentMedia, CommentLike

class CommentSeraizers(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = '__all__'
    def validate_content(self, value):
        if not value.strip():
            raise serializers.ValidationError("Comment bush bulishi kerak emas")
        if len(value) > 280:
            raise serializers.ValidationError("comment maximas 280 dan oshmasligi kerak")
        return value
    
    def validate(self, attrs):
        parent = attrs.get('parent')
        tweet = attrs.get('tweet')
        if parent and parent.tweet != tweet:
            raise serializers.ValidationError("Parent comment faqat shu tweetga tegishli bo‘lishi kerak")
        return attrs

class CommentLikeSerializers(serializers.ModelSerializer):
    class Meta:
        model = CommentLike
        fields = '__all__'

class CommentMediaSerializers(serializers.ModelSerializer):
    class Meta:
        model = CommentMedia
        fields = '__all__'