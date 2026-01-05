from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
from django.urls import path
from .views import *

urlpatterns = [
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    # for register page
    path('register/', RegisterView.as_view()),
    path('profile/edit/', UserProfileView.as_view()),
    path('login/', LoginView.as_view()),
    path('users/', UserProfileView.as_view()),
    path('exit/', LogoutView.as_view()),
    path('usersss/', UserProfileView.as_view())

]