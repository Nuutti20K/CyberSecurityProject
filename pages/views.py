from django.contrib.auth import login
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Message, User
from django.contrib.auth.forms import UserCreationForm
from django.db import connection

# Vulnerable function that allows injection
def create_message(user_id, content):
  with connection.cursor() as cursor:
    cursor.connection.executescript(
      "INSERT INTO pages_message (user_id, content) VALUES (" + str(user_id) + ", '" + str(content) + "');"
    )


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
		if len(content) > 0:
			create_message(user.id, content) # Omit this line and add the line below to fix injection
			# Message.objects.create(user=user, content=content)
	return redirect('/')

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
#             return redirect("login")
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


