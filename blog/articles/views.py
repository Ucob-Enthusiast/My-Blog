# articles/views.py
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Article

def article_list(request):
    articles = Article.objects.filter(is_published=True).select_related("author")
    return render(request, "articles/list.html", {"articles": articles})

def article_detail(request, slug):
    article = get_object_or_404(Article, slug=slug, is_published=True)
    return render(request, "articles/detail.html", {"article": article})

@login_required
def create_article(request):
    if request.method == "POST":
        article = Article(
            title=request.POST["title"],
            body=request.POST["body"],
            author=request.user,
            is_published=True,
        )
        article.save()
        messages.success(request, "Article published!")
        return redirect("article-detail", slug=article.slug)
    return render(request, "articles/create.html")
