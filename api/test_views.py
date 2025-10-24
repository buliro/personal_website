from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

@api_view(['GET'])
def api_health_check(request):
    """
    Simple health check endpoint that doesn't require database access
    """
    return Response({
        'status': 'success',
        'message': 'Django REST Framework API is working!',
        'endpoints': {
            'articles': '/api/articles/',
            'categories': '/api/categories/',
            'tags': '/api/tags/',
            # 'events': '/api/events/',
            # 'feedback': '/api/feedback/',
            # 'mailing': '/api/mailing/',
            'comments': '/api/comments/',
        },
        'version': '1.0.0'
    })

@api_view(['GET'])
def api_info(request):
    """
    API information endpoint
    """
    return Response({
        'api_name': 'Leroy Buliro Portfolio API',
        'description': 'REST API for blog, portfolio, and user interactions',
        'features': [
            'Article management',
            'Comment system',
            'Event listings',
            'Feedback collection',
            'Newsletter signup'
        ],
        'authentication': 'Session-based and Basic Auth',
        'cors_enabled': True,
        'react_ready': True
    })
