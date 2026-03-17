from django.contrib import admin
from django.urls import path, re_path
from django.urls.conf import include
from django.conf.urls.static import static
from django.conf import settings
from django.views.static import serve
from core.react_views import react_app, react_catch_all
from core.angular_views import angular_app, angular_catch_all
from shop.views import secure_graphql_view

urlpatterns = [
    # Admin and API routes (priority)
    path('webmaster-palace/', admin.site.urls),
    path('account/', include('django.contrib.auth.urls')),
    path('account/',include('account.urls')),
    path('api/', include('api.urls')),
    path('api/shop/graphql/', secure_graphql_view, name='shop-graphql'),

    # Static files (explicit patterns to ensure proper MIME types)
    re_path(r'^static/(?P<path>.*)$', serve, {'document_root': settings.STATIC_ROOT}),
    re_path(r'^media/(?P<path>.*)$', serve, {'document_root': settings.MEDIA_ROOT}),

    # Angular app routes
    # path('it-consultation/', angular_app, name='angular_home'),
    # re_path(r'^it-consultation/(?P<path>.*)$', angular_catch_all, name='angular_catch_all'),

    # React app routes (catch-all - must be last)
    # path('', react_app, name='react_home'),
    # re_path(r'^(?P<path>(?!static/|media/|api/|webmaster-palace/|account/|django/).*)/?$', react_catch_all, name='react_catch_all'),
]

# Note: Static files are now handled by explicit URL patterns above
# urlpatterns+= static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
# urlpatterns+= static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

# handler404 = 'core.errorviews.page404'
# handler500 = 'core.errorviews.page500'
# handler400 = 'core.errorviews.page404' # Bad request
# handler403 = 'mysite.views.my_custom_permission_denied_view' # Permission denied