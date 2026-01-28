from graphene_django import DjangoObjectType
from .models import Comment, CommentLike, CommentMedia
import graphene
from apps.accounts.models import CustomUser
from apps.tweets.models import Tweet

class CommentType(DjangoObjectType):
    class Meta:
        model = Comment
        fields = '__all__'

class CommentQuery(graphene.ObjectType):
    comments = graphene.List(CommentType)
    def resolve_comments(root, info):
        return Comment.objects.all()

class CreateComment(graphene.Mutation):
    comment = graphene.Field(CommentType)
    class Arguments:
        user_id = graphene.ID(required=True)
        content = graphene.String(required=True)
        tweet_id = graphene.ID(required=True)

    def mutate(root, info, user_id, content, tweet_id):
        user = CustomUser.objects.get(id=user_id)
        tweet = Tweet.objects.get(id=tweet_id)
        comment = Comment(user=user, content=content, tweet=tweet)
        comment.save()
        return CreateComment(comment=comment)
    
class CommentMutation(graphene.ObjectType):
    create_comment = CreateComment.Field()      