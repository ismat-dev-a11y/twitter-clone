import graphene
from graphene_django import DjangoObjectType
from .models import Tweet,TweetMedia,Like
from apps.accounts.models import CustomUser

class TweetType(DjangoObjectType):
    class Meta:
        model = Tweet
        fields = ['user', 'content', 'parent', 'retweet_of', 'quote_of', 'like_count', 'comment_count', 'retweet_count', 'is_deleted', 'is_hidden']

class Query(graphene.ObjectType):
    tweets = graphene.List(TweetType)

    def resolve_tweets(root, info):
        return Tweet.objects.all()


class TweetCreateType(graphene.Mutation):
    tweet = graphene.Field(TweetType)
    class Arguments:
        user_id = graphene.ID(required=True)
        content = graphene.String(required=True)
        parent_id = graphene.ID()
        retween_of_id = graphene.ID()
        quote_of_id = graphene.ID()
        
    def mutate(self, info, user_id, content, parent_id, retween_of_id, quote_of_id):
        user = CustomUser.objects.get(pk=id)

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

class Mutation(graphene.ObjectType):
    create_tweets = TweetCreateType.Field()


