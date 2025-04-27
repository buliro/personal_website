from django.urls import path
from django.contrib.sitemaps import GenericSitemap
from django.contrib.sitemaps.views import sitemap
from django.views.generic import TemplateView

from core.models import Article
from .sitemaps import StaticViewSitemap
from . import views

app_name = "core"

info_dict = {
    "queryset": Article.objects.filter(status='P'),
    "date_field": "publishdate",
}

sitemaps = {
    "static": StaticViewSitemap,
    "blog": GenericSitemap(info_dict, priority=0.5),
}

urlpatterns = [
    path("lp/", views.LandpageView, name="index"),
    path("", views.HomepageView, name="home"),
    path("logs/", views.BlogView, name="blog"),
    path("logs/<int:pk>/<slug:slug>/", views.PostView, name="article"),
    # path("legal/", LegalView.as_view(), name="legal"),
    path(
        'sitemap.xml',
        sitemap,
        {'sitemaps': sitemaps},
        name='django.contrib.sitemaps.views.sitemap'
    ),
    path(
        'robots.txt',
        TemplateView.as_view(
            template_name="robots.txt",
            content_type="text/plain"
        )
    ),
]
