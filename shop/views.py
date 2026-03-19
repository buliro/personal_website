from __future__ import annotations

from typing import List

from django.conf import settings
from django.http import HttpResponseBadRequest, HttpResponseNotAllowed
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt

from graphene_django.views import GraphQLView

from .schema import schema

MAX_QUERY_LENGTH = getattr(settings, "GRAPHQL_QUERY_MAX_LENGTH", 4096)


@method_decorator(csrf_exempt, name="dispatch")
# @method_decorator(csrf_protect, name="dispatch")
class SecureGraphQLView(GraphQLView):
    """GraphQL view hardened with OWASP-inspired safeguards."""

    graphiql = settings.DEBUG

    def dispatch(self, request, *args, **kwargs):
        if request.method.upper() != "POST":
            return HttpResponseNotAllowed(["POST"])
        return super().dispatch(request, *args, **kwargs)

    def parse_body(self, request):
        payload = super().parse_body(request)
        query = payload.get("query") if isinstance(payload, dict) else None

        if not query:
            return HttpResponseBadRequest("GraphQL query missing")

        if len(query) > MAX_QUERY_LENGTH:
            return HttpResponseBadRequest("GraphQL query too large")

        return payload


secure_graphql_view = SecureGraphQLView.as_view(schema=schema)
