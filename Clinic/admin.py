from django.contrib import admin, messages
from django.utils.safestring import mark_safe

from .models import Clinic , Category
# Register your models here.

class MarriedFilter(admin.SimpleListFilter):
    title = 'Номер кабинета'
    parameter_name = 'room'
    def lookups(self, request, model_admin):
        return [
            ('52', '52 кабинет'),
            ('67', '67 кабинет'),
            ('131', '192 кабинет'),
            ('192', '131 кабинет'),
        ]
    def queryset(self, request, queryset):
        if self.value() == '52':
            return queryset.filter(room__isnull=False)
        elif self.value() == '67':
            return queryset.filter(room__isnull=False)
        elif self.value() == '191':
            return queryset.filter(room__isnull=False)
        elif self.value() == '131':
            return queryset.filter(room__isnull=True)

@admin.register(Clinic)
class ClinicAdmin(admin.ModelAdmin):
    fields = ['title', 'content', 'slug', 'cat', 'room','tags', 'photo','post_photo',]
    prepopulated_fields = {"slug": ("title",)}
    # exclude = ['tags', 'is_published']
    readonly_fields = ['post_photo']
    filter_horizontal = ['tags']
    list_display = ('title', 'post_photo', 'time_create','is_published', 'cat')
    list_display_links = ('title',)
    ordering = ['-time_create', 'title']
    list_editable = ('is_published', )
    list_per_page = 3
    actions = ['set_published', 'set_draft']
    search_fields = ['title__startswith','cat__name']
    list_filter = [MarriedFilter, 'cat__name', 'is_published']
    save_on_top = True

    @admin.display(description="Изображение",ordering='content')
    def post_photo(self, clinic: Clinic):
        if clinic.photo:
            return mark_safe(f"<img src='{clinic.photo.url}' width = 50 > ")
        return "Без фото"

    @admin.action(description="Опубликовать выбранные записи")
    def set_published(self, request, queryset):
        count = queryset.update(is_published=Clinic.Status.PUBLISHED)
        self.message_user(request, f"Изменено {count}записи(ей).")

    @admin.action(description="Снять с публикации выбранные записи")
    def set_draft(self, request, queryset):
        count = queryset.update(is_published=Clinic.Status.DRAFT)
        self.message_user(request, f"{count} записи(ей) сняты с публикации!", messages.WARNING)

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
        list_display = ('id', 'name')
        list_display_links = ('id', 'name')
