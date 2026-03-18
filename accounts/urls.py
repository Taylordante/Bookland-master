from django.urls import path
from . import views

app_name = 'accounts'

urlpatterns = [
    path('login/', views.LoginView, name='login'),
    path('profile/', views.ProfileView, name='profile'),
    path('logout/', views.LogoutView, name='logout'),
    path('register/', views.register_view, name='register'),
]