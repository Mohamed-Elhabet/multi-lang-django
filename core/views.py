from django.shortcuts import render
from django.utils.translation import gettext as _

# Create your views here.

def home(request):
    context = {
        'welcome': _('Hello, welcome to my app')
    }

    return render(request, 'home.html', context)