from django.contrib.sitemaps import Sitemap
from django.urls import reverse

class StaticViewSitemap(Sitemap):
    priority = 0.5
    changefreq = 'monthly'
    template_name = 'sitemap.xml'

    def items(self):
        return ['core:home', 'core:blog', 'core:article']  # URL names defined in your urls.py

    def location(self, item):
        return reverse(item)
