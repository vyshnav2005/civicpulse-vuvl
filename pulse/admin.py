from django.contrib import admin

from .models import Category, Issue


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug")
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Issue)
class IssueAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "status", "location", "created_at")
    list_filter = ("status", "category", "created_at")
    search_fields = ("title", "description", "location")
