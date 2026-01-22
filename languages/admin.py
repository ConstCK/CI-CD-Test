from django.contrib import admin
from .models import Language, Library


@admin.register(Language)
class LanguageAdmin(admin.ModelAdmin):
    list_display = ['name', 'year_created', 'creator', 'popularity_rank']
    list_filter = ['year_created', 'paradigm']
    search_fields = ['name', 'creator', 'description']
    ordering = ['popularity_rank']


@admin.register(Library)
class LibraryAdmin(admin.ModelAdmin):
    list_display = ['name', 'language', 'category', 'version', 'stars', 'downloads']
    list_filter = ['language', 'category', 'license']
    search_fields = ['name', 'description', 'short_description']
    ordering = ['-stars']
