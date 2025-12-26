from django.contrib import admin

from . import models


class SuperuserOnlyAdminMixin:
    """Restrict model management in the admin to superusers."""

    def has_module_permission(self, request):
        return bool(request.user and request.user.is_superuser)

    def has_view_permission(self, request, obj=None):
        return bool(request.user and request.user.is_superuser)

    def has_add_permission(self, request):
        return bool(request.user and request.user.is_superuser)

    def has_change_permission(self, request, obj=None):
        return bool(request.user and request.user.is_superuser)

    def has_delete_permission(self, request, obj=None):
        return bool(request.user and request.user.is_superuser)


@admin.register(models.Category)
class CategoryAdmin(SuperuserOnlyAdminMixin, admin.ModelAdmin):
    list_display = ("name", "slug", "created_at", "updated_at")
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ("name", "slug")
    ordering = ("name",)


@admin.register(models.Product)
class ProductAdmin(SuperuserOnlyAdminMixin, admin.ModelAdmin):
    list_display = ("name", "sku", "category", "unit_price", "currency", "is_active")
    list_filter = ("is_active", "currency", "category")
    search_fields = ("name", "sku", "slug")
    readonly_fields = ("created_at", "updated_at")
    prepopulated_fields = {"slug": ("name",)}
    fieldsets = (
        (None, {"fields": ("name", "slug", "sku", "category", "is_active")}),
        ("Content", {"fields": ("short_description", "description", "features", "badges", "colors")}),
        ("Pricing", {"fields": ("unit_price", "currency")}),
        ("Metadata", {"fields": ("created_at", "updated_at")}),
    )


@admin.register(models.ProductMedia)
class ProductMediaAdmin(SuperuserOnlyAdminMixin, admin.ModelAdmin):
    list_display = ("product", "position", "image_url")
    list_filter = ("product",)
    search_fields = ("product__name", "image_url")


class InventoryInline(admin.TabularInline):
    model = models.Inventory
    extra = 0


@admin.register(models.Inventory)
class InventoryAdmin(SuperuserOnlyAdminMixin, admin.ModelAdmin):
    list_display = ("product", "location", "quantity_on_hand", "reserved", "available")
    list_filter = ("location",)
    search_fields = ("product__name", "product__sku")


class CartItemInline(admin.TabularInline):
    model = models.CartItem
    extra = 0


@admin.register(models.Cart)
class CartAdmin(SuperuserOnlyAdminMixin, admin.ModelAdmin):
    list_display = ("id", "user", "session_key", "currency", "is_active", "created_at")
    list_filter = ("is_active", "currency")
    search_fields = ("id", "session_key", "user__email")
    inlines = (CartItemInline,)


class OrderLineInline(admin.TabularInline):
    model = models.OrderLine
    extra = 0


@admin.register(models.Order)
class OrderAdmin(SuperuserOnlyAdminMixin, admin.ModelAdmin):
    list_display = ("id", "user", "status", "currency", "subtotal", "total", "placed_at")
    list_filter = ("status", "currency")
    search_fields = ("id", "user__email")
    inlines = (OrderLineInline,)


@admin.register(models.OrderLine)
class OrderLineAdmin(SuperuserOnlyAdminMixin, admin.ModelAdmin):
    list_display = ("order", "product", "quantity", "unit_price", "currency")
    list_filter = ("currency",)
    search_fields = ("order__id", "product__name", "product__sku")
