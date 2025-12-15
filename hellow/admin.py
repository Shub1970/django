from django.contrib import admin
from django.utils.html import format_html
from .models import *

# Register your models here.

class BlogCategoryAdmin(admin.ModelAdmin):
    list_display=("title","created_at","updated_at","delete_link","edit_link")
    exclude=["deleted_at"]
    def delete_link(self,obj):
        url = f"{obj.id}/delete"
        return format_html(f"<a href={url} />delete</a>")
    def edit_link(self,obj):
        url = f"{obj.id}/change"
        return format_html(f"<a href={url}>edit</a>")
class BlogAdmin(admin.ModelAdmin):
    list_display=("title","view_image","created_at","updated_at","delete_link","edit_link")
    exclude=["deleted_at"]
    def view_image(self,obj):
        return format_html(f"<img style='width:100px;height:100px' src='{obj.image.url}' />")
    def delete_link(self,obj):
        url = f"{obj.id}/delete"
        return format_html(f"<a href={url} />delete</a>")
    def edit_link(self,obj):
        url = f"{obj.id}/change"
        return format_html(f"<a href={url}>edit</a>")


    



admin.site.register(Blog,BlogAdmin)
admin.site.register(BlogCategory,BlogCategoryAdmin)
