# articles/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path("", views.article_list, name="article-list"),
    path("articles/<slug:slug>/", views.article_detail, name="article-detail"),
    path("articles/new/", views.create_article, name="article-create"),
]
