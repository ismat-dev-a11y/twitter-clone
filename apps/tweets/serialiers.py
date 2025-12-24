from rest_framework import serializers
from .models import Tweet, TweetMedia, Like


class TweetSerializers(serializers.ModelSerializer):
    class Meta:
        model = Tweet
        fields = '__all__'

    def validate(self, attrs):
        if attrs.get('retweet_of') and attrs['user'] == attrs['retween_of'].user:
            raise serializers.ValidationError({'error': "O'zingiz retween qila olmaysiz"})
        return attrs

class TweetMediaSerializers(serializers.ModelSerializer):
    class Meta:
        model = TweetMedia
        fields = '__all__'
        
    def validate(self, attrs):
        media_file = attrs.get('file')
        media_type = attrs.get('media_type')
        if media_type == 'image' and not str(media_file).lower().endswith(('.jpg', '.png', '.jpeg')):
            raise serializers.ValidationError("Image type fayl .jpg/.png/.jpeg bo'lishi kerak")
        return attrs

class LikeSerializers(serializers.ModelSerializer):
    class Meta:
        model = Like
        fields = '__all__'