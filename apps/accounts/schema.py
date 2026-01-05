import graphlib
import graphene
from graphene_django import DjangoObjectType
from django.contrib.auth import authenticate
from .models import CustomUser
from django.contrib.auth import logout


class CustomUserType(DjangoObjectType):
    class Meta:
        model = CustomUser
        fields = ['id', 'username', 'password', 'email', 'bio']

class Query(graphene.ObjectType):
    customuser = graphene.List(CustomUserType)

    def resolve_customuser(root, info):
        return CustomUser.objects.all()

class CustomUserRegister(graphene.Mutation):
    class Arguments:
        email = graphene.String(required=True)
        bio = graphene.String(required=True)
        username = graphene.String(required=True)
        password = graphene.String(required=True)

    user_information = graphene.Field(CustomUserType)
    def mutate(root, info, email, bio, username, password):
        user_information = CustomUser(email=email, bio=bio, username=username)
        user_information.set_password(password)
        user_information.save()
        return CustomUserRegister(user_information=user_information)

class CustomUserLogin(graphene.Mutation):
    class Arguments:
        username = graphene.String(required=True)
        password = graphene.String(required=True)
    users_info = graphene.Field(CustomUserType)
    def mutate(root, info, username, password):
        user = authenticate(username=username, password=password)
        if not user:
            raise Exception('Invalid username or password')
        return CustomUserLogin(users_info=user)
# log out
class LogoutUser(graphene.Mutation):
    success = graphene.Boolean()
    def mutate(root, info):
        user = info.context.user
        if user.is_authenticated:
            logout(info.context)
            return LogoutUser(success=True)
        return LogoutUser(success=False)
    
        
class CustomUsersMutation(graphene.ObjectType):
    register_user = CustomUserRegister.Field()
    login_user = CustomUserLogin.Field()    
    logout_user = LogoutUser.Field()