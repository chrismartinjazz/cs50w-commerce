from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("login", views.login_view, name="login"),
    path("logout", views.logout_view, name="logout"),
    path("register", views.register, name="register"),
    path("new_listing", views.new_listing, name="new_listing"),
    path("watchlist", views.view_watchlist, name="view_watchlist"),
    path("categories", views.view_categories, name="view_categories"),
    path("categories/<int:category_id>", views.view_category, name="view_category"),
    path("<int:listing_id>", views.view_listing, name="view_listing"),
    path("<int:listing_id>/toggle_watchlist", views.toggle_watchlist, name="toggle_watchlist"),
    path("<int:listing_id>/place_bid", views.place_bid, name="place_bid"),
    path("<int:listing_id>/close_auction", views.close_auction, name="close_auction"),
    path("<int:listing_id>/add_comment", views.add_comment, name="add_comment"),
]
