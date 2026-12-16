
from django.shortcuts import render, get_object_or_404
from blog.models import Post


def post_detail(request, id):

    post = get_object_or_404(
        Post.objects,
        id=id,
        is_active=True
    )

    other_posts = Post.objects.filter(
        is_active=True
    ).exclude(
        id=post.id
    ).order_by('-created_at')[:4]

    context = {
        'post': post,
        'other_posts': other_posts,
        'page_title': post.title,
    }

    return render(request, 'post_detail.html', context)
