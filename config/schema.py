import graphene
from apps.tweets.schema import TweetQuery, Mutation
from apps.accounts.schema import Query, CustomUsersMutation
class Query(
    Query,
    TweetQuery
):
    pass
class Mutation(
    Mutation,
    CustomUsersMutation
):
    pass

schema = graphene.Schema(query=Query, mutation=Mutation)
