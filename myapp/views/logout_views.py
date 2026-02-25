from django.contrib.auth import logout
from django.http import HttpResponseRedirect
from django.urls import reverse

def user_logout(request):
    logout(request)
    return HttpResponseRedirect(reverse('login'))