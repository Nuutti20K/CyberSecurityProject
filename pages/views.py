from django.contrib.auth import login
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Message, User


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
			Message.objects.create(user=user, content=content)
	return redirect('/')

def registerView(request):
	if request.method == "POST":
			username = request.POST.get("username")
			password = request.POST.get("password")

			user = User(username=username, password=password)
			try:
				user.save()
				return redirect('home')
			except:
				pass

	return render(request, 'pages/register.html')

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


