from django.shortcuts import render, get_object_or_404
from .models import Post, Category


def post_list(request):
    posts = Post.objects.filter(is_published=True)
    categories = Category.objects.all()
    cat_slug = request.GET.get('category')
    if cat_slug:
        posts = posts.filter(category__slug=cat_slug)
    context = {'posts': posts, 'categories': categories, 'active_cat': cat_slug}
    return render(request, 'blog/list.html', context)


def post_detail(request, slug):
    post = get_object_or_404(Post, slug=slug, is_published=True)
    post.views += 1
    post.save(update_fields=['views'])
    related = Post.objects.filter(is_published=True, category=post.category).exclude(id=post.id)[:3]
    context = {'post': post, 'related': related}
    return render(request, 'blog/detail.html', context)


def category_posts(request, slug):
    category = get_object_or_404(Category, slug=slug)
    posts = Post.objects.filter(is_published=True, category=category)
    context = {'posts': posts, 'category': category}
    return render(request, 'blog/list.html', context)
