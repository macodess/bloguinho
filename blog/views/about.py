
from django.shortcuts import render


def about(request):
    context = {
        'page_title': 'Sobre a Manni',
    }

    return render(request, 'about.html', context)
