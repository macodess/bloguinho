
from django.shortcuts import render, get_object_or_404
from blog.models import Post


def post_detail(request, id):

    post = get_object_or_404(
        Post.objects,
        id=id,
        is_active=True
    )

    context = {
        'post': post,
        'page_title': post.title,
    }

    return render(request, 'post_detail.html', context)
