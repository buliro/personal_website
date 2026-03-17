from django.contrib.contenttypes.models import ContentType
from django.contrib.auth import authenticate, login, logout, get_user_model
from django.middleware.csrf import get_token
from django.shortcuts import get_object_or_404
from django.views.decorators.csrf import ensure_csrf_cookie
from rest_framework import viewsets, status, permissions
from rest_framework.decorators import action, api_view, permission_classes
from rest_framework.response import Response
from core.models import (
    Article, ArticleCategory, ArticleTag, ArticleStat,
    Comment, Event, Feedback, Mailing
)
from .serializers import (
    ArticleSerializer, ArticleListSerializer, ArticleCategorySerializer,
    ArticleTagSerializer, CommentSerializer, EventSerializer,
    FeedbackSerializer, MailingSerializer, StatSerializer,
    ArticleStatSerializer
)
from .utils import get_client_ip


class ArticleViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Article model with CRUD operations
    """
    queryset = Article.objects.filter(status='P').order_by('-publishdate')
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def get_serializer_class(self):
        if self.action == 'list':
            return ArticleListSerializer
        return ArticleSerializer

    def retrieve(self, request, *args, **kwargs):
        """Override retrieve to track article views"""
        instance = self.get_object()

        # Track article view
        ip = get_client_ip(request)
        ArticleStat.objects.get_or_create(
            article=instance,
            IPAddres=ip,
            device=request.META.get('HTTP_USER_AGENT', 'unknown')
        )

        serializer = self.get_serializer(instance)
        return Response(serializer.data)

    @action(detail=True, methods=['post'], permission_classes=[permissions.IsAuthenticated])
    def add_comment(self, request, pk=None):
        """Add a comment to an article"""
        article = self.get_object()
        content = request.data.get('content')
        parent_id = request.data.get('parent_id')

        if not content:
            return Response(
                {'error': 'Content is required'},
                status=status.HTTP_400_BAD_REQUEST
            )

        parent = None
        if parent_id:
            try:
                parent = Comment.objects.get(pk=parent_id)
            except Comment.DoesNotExist:
                return Response(
                    {'error': 'Parent comment not found'},
                    status=status.HTTP_404_NOT_FOUND
                )

        comment = Comment.objects.create(
            user=request.user,
            content_type=article.get_content_type,
            object_id=article.pk,
            content=content,
            parent=parent
        )

        serializer = CommentSerializer(comment)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    @action(detail=True, methods=['get'])
    def comments(self, request, pk=None):
        """Get comments for an article"""
        article = self.get_object()
        comments = article.comments
        serializer = CommentSerializer(comments, many=True)
        return Response(serializer.data)


class ArticleCategoryViewSet(viewsets.ReadOnlyModelViewSet):
    """
    ViewSet for ArticleCategory model (read-only)
    """
    queryset = ArticleCategory.objects.all()
    serializer_class = ArticleCategorySerializer
    permission_classes = [permissions.AllowAny]


class ArticleTagViewSet(viewsets.ReadOnlyModelViewSet):
    """
    ViewSet for ArticleTag model (read-only)
    """
    queryset = ArticleTag.objects.all()
    serializer_class = ArticleTagSerializer
    permission_classes = [permissions.AllowAny]


class CommentViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Comment model
    """
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    def destroy(self, request, *args, **kwargs):
        """Only allow users to delete their own comments or staff"""
        comment = self.get_object()
        if comment.user != request.user and not request.user.is_staff:
            return Response(
                {'error': 'You can only delete your own comments'},
                status=status.HTTP_403_FORBIDDEN
            )
        return super().destroy(request, *args, **kwargs)


class EventViewSet(viewsets.ReadOnlyModelViewSet):
    """
    ViewSet for Event model (read-only)
    """
    queryset = Event.objects.all().order_by('-date')
    serializer_class = EventSerializer
    permission_classes = [permissions.AllowAny]


class CreateOnlyModelViewSet(viewsets.ModelViewSet):
    """
    A viewset that only allows creating instances.
    """
    def list(self, request, *args, **kwargs):
        return Response(status=status.HTTP_405_METHOD_NOT_ALLOWED)

    def retrieve(self, request, *args, **kwargs):
        return Response(status=status.HTTP_405_METHOD_NOT_ALLOWED)

    def update(self, request, *args, **kwargs):
        return Response(status=status.HTTP_405_METHOD_NOT_ALLOWED)

    def partial_update(self, request, *args, **kwargs):
        return Response(status=status.HTTP_405_METHOD_NOT_ALLOWED)

    def destroy(self, request, *args, **kwargs):
        return Response(status=status.HTTP_405_METHOD_NOT_ALLOWED)


# class FeedbackViewSet(CreateOnlyModelViewSet):
#     """
#     ViewSet for Feedback model (create-only)
#     """
#     queryset = Feedback.objects.all()
#     serializer_class = FeedbackSerializer
#     permission_classes = [permissions.AllowAny]


# class MailingViewSet(CreateOnlyModelViewSet):
#     """
#     ViewSet for Mailing model (create-only for newsletter signup)
#     """
#     queryset = Mailing.objects.all()
#     serializer_class = MailingSerializer
#     permission_classes = [permissions.AllowAny]


@api_view(['GET'])
@permission_classes([permissions.AllowAny])
@ensure_csrf_cookie
def get_csrf_token(request):
    """
    Get CSRF token for form submissions
    """
    csrf_token = get_token(request)
    return Response({
        'csrf_token': csrf_token,
        'message': 'CSRF token retrieved successfully',
    })


@api_view(['POST'])
@permission_classes([permissions.AllowAny])
def auth_login(request):
    """
    Authenticate user with email and password
    """
    email = request.data.get('email')
    password = request.data.get('password')

    if not email or not password:
        return Response({
            'error': 'Email and password are required',
        }, status=status.HTTP_400_BAD_REQUEST)

    user = authenticate(request, email=email.lower(), password=password)

    if user:
        login(request, user)
        return Response({
            'user': {
                'id': str(user.id),
                'email': user.email,
                'name': user.get_full_name() or user.username,
                'is_staff': user.is_staff,
            },
            'message': 'Login successful',
        })
    else:
        return Response({
            'error': 'Invalid email or password'
        }, status=status.HTTP_401_UNAUTHORIZED)


@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def auth_logout(request):
    """
    Logout current user
    """
    logout(request)
    return Response({
        'message': 'Logout successful'
    })


@api_view(['GET'])
@permission_classes([permissions.AllowAny])
def auth_user(request):
    """
    Get current authenticated user info
    """
    if request.user.is_authenticated:
        return Response({
            'user': {
                'id': str(request.user.id),
                'email': request.user.email,
                'name': request.user.get_full_name() or request.user.username,
                'is_staff': request.user.is_staff,
            },
            'is_authenticated': True
        })
    else:
        return Response({
            'user': None,
            'is_authenticated': False
        })