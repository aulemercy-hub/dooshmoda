from django.shortcuts import render, get_object_or_404
from .models import Post, Category
from datetime import datetime
from django.contrib import messages
from .forms import ContactForm

def home(request):
    featured_post = Post.objects.filter(featured=True).first()
    if not featured_post:
        featured_post = Post.objects.order_by("-created_at").first() 
    posts = Post.objects.all().order_by("-created_at")
    return render(request, "blog/home.html", { "featured_post": featured_post, "posts": posts, "year": datetime.now().year})

def post_detail(request, slug):
    post = get_object_or_404(Post, slug=slug)
    return render(request, "blog/post_detail.html", {"post": post, "year": datetime.now().year})


def category_posts(request, slug):
    category = get_object_or_404(Category, slug=slug)
    posts = category.posts.all().order_by("-created_at")
    return render(request, "blog/category_posts.html", {
        "category": category,
        "posts": posts,
        "year": datetime.now().year
    })

def about(request):
    return render(request, "blog/about.html")

def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            # Here you could save to DB or send an email
            messages.success(request, "Thank you for reaching out! We’ll get back to you soon.")
            form = ContactForm()  # reset form after submission
    else:
        form = ContactForm()
    return render(request, "blog/contact.html", {"form": form})