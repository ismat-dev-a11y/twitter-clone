import graphene
from graphene_django import DjangoObjectType
from .models import Tweet,TweetMedia,Like
from apps.accounts.models import CustomUser

class TweetType(DjangoObjectType):
    class Meta:
        model = Tweet
        fields = '__all__'
    
class LikeType(DjangoObjectType):
    class Meta:
        model = Like
        fields = ['id', 'user', 'tweet']

class TweetQuery(graphene.ObjectType):
    tweets = graphene.List(TweetType)
    likes = graphene.List(LikeType)

    def resolve_tweets(root, info):
        return Tweet.objects.prefetch_related('comments', 'likes').all()
    
    def resolve_likes(root, info):
        return Like.objects.select_related('user', 'tweet').all()


class TweetCreateType(graphene.Mutation):
    tweet = graphene.Field(TweetType)
    class Arguments:
        user_id = graphene.ID(required=True)
        content = graphene.String(required=True)
        parent_id = graphene.ID()
        retween_of_id = graphene.ID()
        quote_of_id = graphene.ID()
        
    def mutate(self, info, user_id, content, parent_id, retween_of_id, quote_of_id):
        user = CustomUser.objects.get(pk=user_id)
        parent = Tweet.objects.get(pk=parent_id) if parent_id else None
        retween_of = Tweet.objects.get(pk=retween_of_id) if retween_of_id else None
        quote_of = Tweet.objects.get(pk=quote_of_id) if quote_of_id else None

        tweet = Tweet.objects.create(
            user=user,
            content=content,
            parent=parent,
            retween_of=retween_of,
            quote_of=quote_of
        )
        return TweetCreateType(tweet=tweet)
    
class LikeCreateType(graphene.Mutation):
    like = graphene.Field(LikeType)
    class Arguments:
        user_id = graphene.ID(required=True)
        tweet_id = graphene.ID(required=True)
    
    def mutate(self, info, user_id, tweet_id):
        user = CustomUser.objects.get(pk=user_id)
        tweet = Tweet.objects.get(pk=tweet_id)
        like = Like.objects.create(user_id=user, tweet_id=tweet)
        return LikeCreateType(like=like)
    

class Mutation(graphene.ObjectType):
    create_tweets = TweetCreateType.Field()
    create_likes = LikeCreateType.Field()


