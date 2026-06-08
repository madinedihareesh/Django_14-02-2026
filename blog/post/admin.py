from django.contrib import admin
from .models import Posts

# Register your models here.
@admin.register(Posts)
class Postadmin(admin.ModelAdmin):
    list_display=['id','title']
    list_display_links=['id','title']
    list_filter=['title']
    search_fields=['title']
    



