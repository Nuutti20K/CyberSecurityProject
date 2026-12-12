from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView
from .views import homePageView, registerView, loginView, addView, messagesView, removeView

urlpatterns = [
  path('', homePageView, name='home'),
  path('register/', registerView, name='register'),
  path('login/', loginView, name='login'), # Omit this line and add the line below to fix login
  # path('login/', LoginView.as_view(template_name='pages/login.html', name='login')),
  path('add/', addView, name='add'),
  path('remove/', removeView, name='add'),
  path('messages/', messagesView, name='messages'),
	path('logout/', LogoutView.as_view(next_page='/'))
]
