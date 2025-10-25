from django.contrib import admin
from django.urls import path, re_path
from django.urls.conf import include
from django.conf.urls.static import static
from django.conf import settings
from core.react_views import react_app, react_catch_all

urlpatterns = [
    path('webmaster-palace/', admin.site.urls),
    path('account/', include('django.contrib.auth.urls')),
    path('account/',include('account.urls')),
    path('api/', include('api.urls')),
    path('', include('core.urls')),
    # path('shop/', include('store.urls')),

    # React app routes (catch-all - must be last)
    path('react/', react_app, name='react_home'),
    re_path(r'^(?P<path>(?!static|media).*)/?$', react_catch_all, name='react_catch_all'),
]
urlpatterns+= static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
urlpatterns+= static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

handler404 = 'core.errorviews.page404'
handler500 = 'core.errorviews.page500'
handler400 = 'core.errorviews.page404' # Bad request
# handler403 = 'mysite.views.my_custom_permission_denied_view' # Permission denied