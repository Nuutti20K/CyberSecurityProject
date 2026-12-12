import logging
from django.contrib.auth import login
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Message, User
from django.contrib.auth.forms import UserCreationForm
from django.db import connection
from django.core.exceptions import PermissionDenied
from django.contrib.auth.signals import user_login_failed
from django.dispatch import receiver

logger = logging.getLogger('security')

# Vulnerable function that allows injection
def create_message(user_id, content):
	with connection.cursor() as cursor:
		cursor.connection.executescript(
			"INSERT INTO pages_message (user_id, content) VALUES (" + str(user_id) + ", '" + str(content) + "');"
		)

# This logs failed login requests and should be included for the fix
# @receiver(user_login_failed)
# def log_failed_login(sender, credentials, request, **kwargs):
#     logger.warning(
#         'FAILED LOGIN ATTEMPT | Username: %s',
#         credentials.get('username', 'unknown')
#     )

@login_required
def messagesView(request):
	id = int(request.GET.get('id')) # remove this line and add the one below for the fix
	# id = request.user.id
	messages = Message.objects.filter(user=id)
	context = {'messages': messages}
	return render(request, 'pages/messages.html', context)

@login_required
def homePageView(request):
	messages = Message.objects.all()
	context = {'messages': messages}
	return render(request, 'pages/index.html', context)

@login_required
def addView(request):
	if request.method == 'POST':
		user = request.user
		content = request.POST.get('content')
		if len(content) > 0 and len(content) <= 200:
			create_message(user.id, content) # Omit this line and add the line below to fix injection
			# Message.objects.create(user=user, content=content)
	return redirect('/')

@login_required
def removeView(request):
	if request.method == 'POST':
		id = request.POST.get('messageId')
		message = get_object_or_404(Message, id=id)
		# if message.user != request.user:
		# 	logger.warning(
		# 	  'UNAUTHORIZED MESSAGE DELETION | '
		# 	  'User ID: %s | Message ID: %s',
		# 	  request.user.id,
		# 	  message.id
		# 	)
		# 	raise PermissionDenied
		# logger.info(
		#   'MESSAGE DELETED | User ID: %s | Message ID: %s',
		#   request.user.id,
		#   message.id
		# )
		message.delete()
	return redirect('/messages/?id=' + str(request.user.id)) # Omit this line and add the line below to fix
	# return redirect('/messages')

# This is the flawed register view
def registerView(request):
	if request.method == "POST":
			username = request.POST.get("username")
			password = request.POST.get("password")

			user = User(username=username, password=password)
			try:
				user.save()
				return redirect('login')
			except:
				pass

	return render(request, 'pages/register.html')

# This is the fixed register view
# def registerView(request):
#     if request.method == "POST":
#         form = UserCreationForm(request.POST)
# 
#         if form.is_valid():
#             form.save()
#             return redirect('login')
# 
#     else:
#         form = UserCreationForm()
# 
#     return render(request, 'pages/register.html', {'form': form})

def loginView(request):
	if request.method == "POST":
		username = request.POST.get("username")
		password = request.POST.get("password")

		try:
			user = User.objects.get(username=username)
			if user.password == password:
				login(request, user)
				return redirect('home')
		except User.DoesNotExist:
			pass
		
	return render(request, 'pages/login.html')


