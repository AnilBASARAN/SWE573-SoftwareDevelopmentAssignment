
from django.contrib import admin
from .models import Craft, CraftPart, Category, Tag


class CraftPartInline(admin.TabularInline):
    model = CraftPart
    extra = 0


@admin.register(Craft)
class CraftAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'owner')
    inlines = [CraftPartInline]


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'approved')
    list_editable = ('approved',)
    search_fields = ('name',)

admin.site.register(Tag)
