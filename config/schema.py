import graphene
from apps.tweets.schema import TweetQuery, Mutation
from apps.accounts.schema import Query, CustomUsersMutation
from apps.comments.scheme import CommentQuery, CommentMutation
class Query(
    Query,
    TweetQuery,
    CommentQuery
):
    pass
class Mutation(
    Mutation,
    CustomUsersMutation,
    CommentMutation
):
    pass    

schema = graphene.Schema(query=Query, mutation=Mutation)
