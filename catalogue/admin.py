from django.contrib import admin
from .models import Genre, Manhwa

# Register your models here.
@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)

@admin.register(Manhwa)
class ManhwaAdmin(admin.ModelAdmin):
    list_display = ("title", "author", "artist", "publication_status", "release_year")
    list_filter = ("publication_status", "release_year", "genres")
    search_fields = ("title", "alternative_title", "author", "artist")
    filter_horizontal = ("genres",)
