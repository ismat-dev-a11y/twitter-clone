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
        if not media_file:
            raise serializers.ValidationError("Fayl majburiy")
        file_name = media_file.name.lower()
        if media_type == 'image':
            if not file_name.endswith(('.jpg', '.jpeg', '.png')):
                raise serializers.ValidationError(
                    "Ruxsat etilgan image: jpg, jpeg, png"
                )
        elif media_type == 'video':
            if not file_name.endswith(('.mp4', '.mov', '.avi')):
                raise serializers.ValidationError(
                    "Ruxsat etilgan video: mp4, mov, avi"
                )
        else:
            raise serializers.ValidationError("Media type noto'g'ri")

        return attrs

class LikeSerializers(serializers.ModelSerializer):
    class Meta:
        model = Like
        fields = '__all__'