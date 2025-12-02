from django.urls import path
from .views import Home, PokemonList, PokemonDetail, CreateUserView, LoginView, VerifyUserView
urlpatterns = [
    path('users/register/', CreateUserView.as_view(), name='register'),
    path('users/login/', LoginView.as_view(), name='login'),
    path('users/token/refresh/', VerifyUserView.as_view(), name='token_refresh'),
    path('',Home.as_view(),name='home'),
    path('pokemon/', PokemonList.as_view(), name='pokemon-list'),
    path('pokemon/<int:id>/', PokemonDetail.as_view(), name='pokemon-detail'),
    
]