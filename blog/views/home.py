
from django.shortcuts import render
from blog.models import Post


def home(request):

    posts = Post.objects.filter(is_active=True).order_by('-created_at')

    context = {
        'posts': posts,
        'page_title': 'Nossos Trabalhos',
    }

    return render(request, 'home.html', context)
