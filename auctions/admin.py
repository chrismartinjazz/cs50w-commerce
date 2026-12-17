from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from . models import User, Category, Listing, Bid, Comment

class ListingAdmin(admin.ModelAdmin):
    filter_horizontal = ("watching",)

admin.site.register(User, UserAdmin)
admin.site.register(Category)
admin.site.register(Listing, ListingAdmin)
admin.site.register(Bid)
admin.site.register(Comment)