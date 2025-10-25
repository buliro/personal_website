from rest_framework import serializers
from core.models import (
    Article, ArticleCategory, ArticleTag, ArticleStat,
    Comment, Event, Feedback, Mailing, Stat
)
from django.contrib.auth import get_user_model

User = get_user_model()


class UserSerializer(serializers.ModelSerializer):
    """Serializer for User model"""

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 'date_joined']
        read_only_fields = ['id', 'date_joined']


class ArticleCategorySerializer(serializers.ModelSerializer):
    """Serializer for ArticleCategory model"""

    class Meta:
        model = ArticleCategory
        fields = ['id', 'name', 'slug']


class ArticleTagSerializer(serializers.ModelSerializer):
    """Serializer for ArticleTag model"""

    class Meta:
        model = ArticleTag
        fields = ['name', 'slug']


class CommentSerializer(serializers.ModelSerializer):
    """Serializer for Comment model"""
    user = UserSerializer(read_only=True)
    replies = serializers.SerializerMethodField()

    class Meta:
        model = Comment
        fields = [
            'id', 'user', 'content', 'timestamp', 'is_flagged',
            'parent', 'replies', 'is_parent'
        ]
        read_only_fields = ['id', 'timestamp', 'is_parent']

    def get_replies(self, obj):
        if obj.is_parent:
            replies = obj.replies()
            return CommentSerializer(replies, many=True, context=self.context).data
        return []


class ArticleSerializer(serializers.ModelSerializer):
    """Serializer for Article model"""
    category = ArticleCategorySerializer(read_only=True)
    tags = ArticleTagSerializer(many=True, read_only=True)
    comments = CommentSerializer(many=True, read_only=True)
    view_count = serializers.SerializerMethodField()
    comment_count = serializers.SerializerMethodField()

    class Meta:
        model = Article
        fields = [
            'id', 'title', 'slug', 'writer', 'credit', 'publishdate',
            'updated_at', 'extract', 'content', 'likes', 'status',
            'featureimage', 'featureimageURI', 'category', 'tags',
            'comments', 'view_count', 'comment_count', 'url'
        ]
        read_only_fields = ['id', 'view_count', 'comment_count', 'url']

    def get_view_count(self, obj):
        return obj.viewCount

    def get_comment_count(self, obj):
        return obj.commentCount


class ArticleListSerializer(serializers.ModelSerializer):
    """Lightweight serializer for article lists"""
    category = ArticleCategorySerializer(read_only=True)
    tags = ArticleTagSerializer(many=True, read_only=True)
    view_count = serializers.SerializerMethodField()
    comment_count = serializers.SerializerMethodField()

    class Meta:
        model = Article
        fields = [
            'id', 'title', 'slug', 'writer', 'publishdate',
            'extract', 'likes', 'featureimage', 'featureimageURI',
            'category', 'tags', 'view_count', 'comment_count', 'url'
        ]
        read_only_fields = ['id', 'view_count', 'comment_count', 'url']

    def get_view_count(self, obj):
        return obj.viewCount

    def get_comment_count(self, obj):
        return obj.commentCount


class EventSerializer(serializers.ModelSerializer):
    """Serializer for Event model"""

    class Meta:
        model = Event
        fields = [
            'id', 'date', 'name', 'slug', 'location',
            'poster', 'posterURI', 'url'
        ]
        read_only_fields = ['id']


class FeedbackSerializer(serializers.ModelSerializer):
    """Serializer for Feedback model"""

    class Meta:
        model = Feedback
        fields = ['id', 'postdate', 'content', 'ratings', 'source']
        read_only_fields = ['id', 'postdate']


class MailingSerializer(serializers.ModelSerializer):
    """Serializer for Mailing model"""

    class Meta:
        model = Mailing
        fields = ['id', 'date', 'email']
        read_only_fields = ['id', 'date']


class StatSerializer(serializers.ModelSerializer):
    """Serializer for Stat model"""

    class Meta:
        model = Stat
        fields = ['IPAddres', 'page', 'device', 'visited']
        read_only_fields = ['visited']


class ArticleStatSerializer(serializers.ModelSerializer):
    """Serializer for ArticleStat model"""
    article = ArticleListSerializer(read_only=True)

    class Meta:
        model = ArticleStat
        fields = ['IPAddres', 'article', 'device', 'visited']
        read_only_fields = ['visited']
