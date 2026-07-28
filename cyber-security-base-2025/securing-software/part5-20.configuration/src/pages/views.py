from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.models import User
from django.db import transaction
from .models import Account


@transaction.atomic
def transfer(sender, receiver, amount):
	acc1 = Account.objects.get(user=sender)
	acc2 = Account.objects.get(user=receiver)

	if acc1.balance < amount or amount <= 0 or sender == receiver:
		return


	acc1.balance -= amount
	acc2.balance += amount

	acc1.save()
	acc2.save()


@login_required
def transferView(request):
	if request.method == 'POST':
		receiver = User.objects.get(username=request.POST.get('to'))
		amount = int(request.POST.get('amount'))
		transfer(request.user, receiver, amount)

	return redirect('/')

@login_required
def homePageView(request):
	accounts = Account.objects.exclude(user_id=request.user.id)
	return render(request, 'pages/index.html', {'accounts': accounts})
