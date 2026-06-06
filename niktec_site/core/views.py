from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Service, Portfolio, Project, TeamMember, ProjectUpdate, Testimonial
from blog.models import Post
from shop.models import Product


def home(request):
    services = Service.objects.filter(is_active=True)
    portfolio = Portfolio.objects.filter(is_active=True)
    projects = Project.objects.filter(is_active=True)
    team = TeamMember.objects.filter(is_active=True)
    updates = ProjectUpdate.objects.filter(is_published=True)[:3]
    testimonials = Testimonial.objects.filter(is_active=True)
    recent_posts = Post.objects.filter(is_published=True).order_by('-published_at')[:3]
    featured_products = Product.objects.filter(is_active=True, is_featured=True)[:4]

    context = {
        'services': services,
        'portfolio': portfolio,
        'projects': projects,
        'team': team,
        'updates': updates,
        'testimonials': testimonials,
        'recent_posts': recent_posts,
        'featured_products': featured_products,
    }
    return render(request, 'core/home.html', context)


def contact(request):
    return redirect('https://us21.list-manage.com/contact-form?u=d38569a23160fb4b04f12d80c&form_id=b5806432aa4d9ce13f8facdc4878962c')
