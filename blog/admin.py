from django.contrib import admin


from blog.models import category
from blog.models import post

# Register your models here.
class postAdmin(admin.ModelAdmin):
    prepopulated_fields = {"slug":("title",)}

admin.site.register(category)
admin.site.register(post,postAdmin)