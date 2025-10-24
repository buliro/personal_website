from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views
from . import test_views

# Create a router and register our viewsets with it
router = DefaultRouter()
router.register(r'articles', views.ArticleViewSet)
router.register(r'categories', views.ArticleCategoryViewSet)
router.register(r'tags', views.ArticleTagViewSet)
router.register(r'comments', views.CommentViewSet)
router.register(r'events', views.EventViewSet)
router.register(r'feedback', views.FeedbackViewSet)
router.register(r'mailing', views.MailingViewSet)

app_name = 'api'

urlpatterns = [
    # Test endpoints (no database required)
    path('health/', test_views.api_health_check, name='health_check'),
    path('info/', test_views.api_info, name='api_info'),

    # Main API endpoints
    path('', include(router.urls)),

    # Include DRF's browsable API login/logout views
    path('auth/', include('rest_framework.urls')),
]
