
from django.shortcuts import render
from django.db.models import Q
from blog.models import Post


def search(request):

    query = request.GET.get('q', '').strip()

    posts = Post.objects.none()

    if query:
        posts = Post.objects.filter(
            Q(title__icontains=query) |
            Q(summary__icontains=query) |
            Q(textbody__icontains=query),
            is_active=True
        ).order_by('-created_at')

    context = {
        'posts': posts,
        'query': query,
        'page_title': 'Resultados da busca',
    }

    return render(request, 'search_results.html', context)
