from django.shortcuts import render
from django.http import HttpResponse
from django.conf import settings
import os


def react_app(request):
    """
    Serve React app for all non-API routes
    """
    try:
        # Path to React build index.html in the container
        index_path = os.path.join(settings.REACT_BUILD_DIR, 'index.html')

        with open(index_path, 'r') as f:
            html_content = f.read()

        return HttpResponse(html_content)
    except FileNotFoundError:
        return HttpResponse(
            """
            <html>
            <head><title>React App Not Found</title></head>
            <body>
                <h1>React App Not Found</h1>
                <p>The React build files are not available.</p>
                <p>Please ensure:</p>
                <ul>
                    <li>React app has been built: <code>npm run build</code></li>
                    <li>Build files are copied to the container</li>
                    <li>Django settings are configured correctly</li>
                </ul>
                <p><a href="/api/">Visit API Documentation</a></p>
            </body>
            </html>
            """,
            status=404
        )


def react_catch_all(request, path=''):
    """
    Catch-all view for React Router routes
    This handles client-side routing for React
    """
    return react_app(request)
