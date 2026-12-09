from django.urls import path

from .views import homePageView, registerView, loginView, addView

urlpatterns = [
    path('', homePageView, name='home'),
    path('register/', registerView, name='register'),
    path('login/', loginView, name='login'),
    path('add/', addView, name='add')
]
