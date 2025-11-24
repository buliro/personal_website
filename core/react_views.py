from django.http import Http404, HttpResponse
from django.conf import settings
from django.utils._os import safe_join
from django.views.static import serve as django_static_serve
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
    """Serve static React assets or fall back to the SPA entrypoint."""
    if path:
        try:
            file_path = safe_join(settings.REACT_BUILD_DIR, path)
        except ValueError:
            raise Http404("Invalid path")

        if os.path.isfile(file_path):
            return django_static_serve(request, path, document_root=settings.REACT_BUILD_DIR)

    return react_app(request)
