from django.http import HttpResponse
from .models import Message


# Create your views here.

def homePageView(request):
	key = request.GET.get('id')
	message = Message.objects.get(pk=key)
	content = message.content
	return HttpResponse(content)
