import graphene
from apps.accounts  .schema import Query, Mutation

schema = graphene.Schema(query=Query, mutation=Mutation)