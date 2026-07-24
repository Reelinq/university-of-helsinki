from django.http import HttpResponse


# Create your views here.

def addPageView(request):
	firstNumber = request.GET.get('first')
	secondNumber = request.GET.get('second')
	result = int(firstNumber) + int(secondNumber)
	return HttpResponse(str(result))


def multiplyPageView(request):
	firstNumber = request.GET.get('first')
	secondNumber = request.GET.get('second')
	result = int(firstNumber) * int(secondNumber)
	return HttpResponse(str(result))
