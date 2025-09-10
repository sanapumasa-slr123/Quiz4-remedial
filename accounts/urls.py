from django.urls import path
from .views import signin_view, profile_create_view, profile_view, logout_view, signup_view
from django.urls import path
from . import views
app_name = 'auth'
urlpatterns = [
    path('signin/', signin_view, name='signin'),
    path('signout/', logout_view, name='signout'),
    path('signup/', signup_view, name='signup'),
    path('profile/', profile_view, name='profile_view'),
    path('profile/create/', profile_create_view, name='profile_create'), #remove
    path('', views.home_view, name='home'),
]