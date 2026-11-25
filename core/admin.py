from django.contrib import admin

from .models import ContactLead, Project


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'category_tag', 'order', 'is_featured', 'created_at')
    list_editable = ('order', 'is_featured')
    list_filter = ('is_featured', 'tag_style')
    search_fields = ('title', 'description')


@admin.register(ContactLead)
class ContactLeadAdmin(admin.ModelAdmin):
    list_display = ('name', 'contact', 'is_contacted', 'created_at')
    list_editable = ('is_contacted',)
    list_filter = ('is_contacted', 'created_at')
    search_fields = ('name', 'contact', 'message')
