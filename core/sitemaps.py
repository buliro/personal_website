from django.contrib.sitemaps import Sitemap
from django.urls import reverse

class StaticViewSitemap(Sitemap):
    changefreq = 'monthly'
    priority = 0.5
    template_name = 'sitemap.xml'

    def items(self):
        """ URL names defined in your urls.py
        """
        return ['core:home', 'core:blog']

    def location(self, item):
        return reverse(item)
