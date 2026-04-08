from __future__ import annotations

from decimal import Decimal
import json

import graphene
from django.conf import settings
from django.db.models import Prefetch
from graphene_django import DjangoObjectType
from graphql import GraphQLError

from .models import Product, Category, ProductMedia
from .utils.currency import convert_amount, SUPPORTED_CURRENCIES


def normalize_string_list(value) -> list[str]:
    """Return a predictable list of strings from JSONField-backed values."""
    if value is None or value == "":
        return []

    if isinstance(value, str):
        try:
            parsed = json.loads(value)
        except json.JSONDecodeError:
            return [value]
        return normalize_string_list(parsed)

    if isinstance(value, (list, tuple)):
        return [str(item) for item in value if item not in (None, "")]

    return [str(value)]


class ProductMediaType(DjangoObjectType):
    class Meta:
        model = ProductMedia
        fields = ("id", "image_url", "alt_text", "position")


class CategoryType(DjangoObjectType):
    class Meta:
        model = Category
        fields = ("id", "name", "slug", "description")


class ProductType(DjangoObjectType):
    features = graphene.List(graphene.String, description="Product feature highlights")
    badges = graphene.List(graphene.String, description="Display badges for merchandising")
    colors = graphene.List(graphene.String, description="Available color labels")
    images = graphene.List(graphene.String, description="Ordered gallery images for the product")
    available_inventory = graphene.Int(description="Available sellable inventory")
    primary_image = graphene.String(description="Primary media asset URL")
    in_stock = graphene.Boolean(description="True if the product is currently available for sale")
    price = graphene.Decimal(
        description="Unit price converted into the requested currency (falls back to product currency)",
        currency=graphene.Argument(graphene.String, required=False),
    )

    class Meta:
        model = Product
        fields = (
            "id",
            "name",
            "slug",
            "sku",
            "short_description",
            "description",
            "features",
            "badges",
            "colors",
            "unit_price",
            "currency",
            "is_active",
            "in_stock",
            "category",
            "media",
            "created_at",
            "updated_at",
        )

    def resolve_images(self, info):
        if hasattr(self, "prefetched_media"):
            return [media.image_url for media in self.prefetched_media]
        return list(self.media.order_by("position").values_list("image_url", flat=True))

    def resolve_features(self, info):
        return normalize_string_list(getattr(self, "features", []))

    def resolve_badges(self, info):
        return normalize_string_list(getattr(self, "badges", []))

    def resolve_colors(self, info):
        return normalize_string_list(getattr(self, "colors", []))

    def resolve_available_inventory(self, info):
        return self.available_inventory

    def resolve_primary_image(self, info):
        return self.primary_image

    def resolve_in_stock(self, info):
        return bool(getattr(self, "in_stock", False))

    def resolve_price(self, info, currency: str | None = None):
        amount: Decimal = getattr(self, "unit_price", Decimal("0"))
        source_currency = self.currency

        target_currency = currency.upper() if currency else source_currency
        if target_currency not in SUPPORTED_CURRENCIES:
            raise GraphQLError(f"Unsupported currency '{target_currency}'")

        if target_currency == source_currency:
            return amount

        try:
            return convert_amount(amount, source_currency, target_currency)
        except ValueError as exc:  # pragma: no cover - convert_amount already validates inputs
            raise GraphQLError(str(exc)) from exc


class Query(graphene.ObjectType):
    products = graphene.List(
        ProductType,
        category_slug=graphene.String(required=False),
        search=graphene.String(required=False),
        is_active=graphene.Boolean(required=False),
        limit=graphene.Int(required=False, default_value=50),
        currency=graphene.String(required=False),
    )

    categories = graphene.List(CategoryType)

    def resolve_products(self, info, category_slug=None, search=None, is_active=True, limit=50, currency=None):
        limit = max(1, min(limit, 100))  # Safety guard against unreasonable limits

        queryset = (
            Product.objects.with_category()
            .with_inventory()
            .prefetch_related(Prefetch("media", queryset=ProductMedia.objects.order_by("position"), to_attr="prefetched_media"))
        )

        if is_active is not None:
            queryset = queryset.filter(is_active=is_active)

        if category_slug:
            queryset = queryset.filter(category__slug__iexact=category_slug)

        if search:
            queryset = queryset.filter(name__icontains=search)

        products = list(queryset[:limit])

        # Cache the requested target currency on each product instance for resolver reuse
        target_currency = currency.upper() if currency else None
        if target_currency and target_currency in SUPPORTED_CURRENCIES:
            for product in products:
                setattr(product, "_requested_currency", target_currency)

        return products

    def resolve_categories(self, info):
        return Category.objects.all()

schema = graphene.Schema(query=Query, auto_camelcase=True)
