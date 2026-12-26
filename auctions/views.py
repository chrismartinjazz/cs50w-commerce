from django import forms

from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.db import IntegrityError
from django.db.models import Max
from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render
from django.urls import reverse

from .models import User, Category, Listing, Bid, Comment


class NewListingForm(forms.ModelForm):
    class Meta:
        model = Listing
        fields = ["title", "description", "starting_bid", "image_url", "category"]

        # Apply bootstrap styling to form
        widgets = {
            "title": forms.TextInput(attrs={"class": "form-control"}),
            "description": forms.Textarea(attrs={"class": "form-control"}),
            "starting_bid": forms.NumberInput(attrs={"class": "form-control"}),
            "image_url": forms.TextInput(attrs={"class": "form-control"}),
            "category": forms.Select(attrs={"class": "form-control"}),
        }


class PlaceBidForm(forms.ModelForm):
    class Meta:
        model = Bid
        fields = ["value"]

        # Apply bootstrap styling to form
        widgets = {
            "value": forms.NumberInput(attrs={"class": "form-control"})
        }


class AddCommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ["body"]
        labels = {
            "body": "",
        }

        # Apply bootstrap styling to form
        widgets = {
            "body": forms.TextInput(attrs={"class": "form-control"}),
        }


def index(request):
    active_listings = Listing.objects.filter(active=True).annotate(highest_bid_value=Max("bids__value"))
    closed_listings = Listing.objects.filter(active=False)
    return render(request, "auctions/index.html", {
        "active_listings": active_listings,
        "closed_listings": closed_listings
    })


def login_view(request):
    if request.method == "POST":

        # Attempt to sign user in
        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(request, username=username, password=password)

        # Check if authentication successful
        if user is not None:
            login(request, user)
            return HttpResponseRedirect(reverse("index"))
        else:
            return render(request, "auctions/login.html", {
                "message": "Invalid username and/or password."
            })
    else:
        return render(request, "auctions/login.html")


def logout_view(request):
    logout(request)
    return HttpResponseRedirect(reverse("index"))


def register(request):
    if request.method == "POST":
        username = request.POST["username"]
        email = request.POST["email"]

        # Ensure password matches confirmation
        password = request.POST["password"]
        confirmation = request.POST["confirmation"]
        if password != confirmation:
            return render(request, "auctions/register.html", {
                "message": "Passwords must match."
            })

        # Attempt to create new user
        try:
            user = User.objects.create_user(username, email, password)
            user.save()
        except IntegrityError:
            return render(request, "auctions/register.html", {
                "message": "Username already taken."
            })
        login(request, user)
        return HttpResponseRedirect(reverse("index"))
    else:
        return render(request, "auctions/register.html")


@login_required
def new_listing(request):
    if request.method == "POST":
        form = NewListingForm(request.POST)
        if form.is_valid():
            new_listing = form.save(commit=False)
            new_listing.owner = request.user
            new_listing.save()
            return HttpResponseRedirect(reverse("index"))
    else:
        form = NewListingForm()

    return render(request, "auctions/new_listing.html", {
        "form": form
    })


@login_required
def view_watchlist(request):
    watchlist = request.user.watchlist.filter(active=True).annotate(highest_bid_value=Max("bids__value"))
    return render(request, "auctions/watchlist.html", {
        "watchlist": watchlist
    })


def view_listing(request, listing_id, error=None):
    listing = Listing.objects.get(pk=listing_id)
    if listing:
        number_of_bids = listing.bids.count()
        highest_bid = listing.bids.order_by("-value").first()

        # Unauthenticated user can view an item, but won't have a watchlist.
        if request.user.is_authenticated:
            on_watchlist = request.user.watchlist.filter(id=listing.id).exists()
        else:
            on_watchlist = False

        comments = listing.comments.all()
        place_bid_form = PlaceBidForm()
        add_comment_form = AddCommentForm()
        return render(request, "auctions/listing.html", {
            "listing": listing,
            "number_of_bids": number_of_bids,
            "highest_bid": highest_bid,
            "on_watchlist": on_watchlist,
            "comments": comments,
            "place_bid_form": place_bid_form,
            "add_comment_form": add_comment_form,
            "error": error,
        })
    else:
        return HttpResponseRedirect(reverse("index"))


@login_required
def toggle_watchlist(request, listing_id):
    listing = Listing.objects.get(pk=listing_id)
    if listing:
        if request.user.watchlist.filter(pk=listing_id).exists():
            request.user.watchlist.remove(listing)
        else:
            request.user.watchlist.add(listing)
    return view_listing(request, listing_id)


@login_required
def place_bid(request, listing_id):
    if request.method == "POST":
        listing = Listing.objects.get(pk=listing_id)
        if listing:
            form = PlaceBidForm(request.POST)
            if form.is_valid():
                highest_bid_value = listing.bids.aggregate(value=Max("value"))["value"]
                if bid_is_valid(form.cleaned_data["value"], highest_bid_value, listing.starting_bid):
                    new_bid = form.save(commit=False)
                    new_bid.bidder = request.user
                    new_bid.listing = listing
                    new_bid.save()
                    return view_listing(request, listing_id)
                else:
                    error = f"You must bid more than ${highest_bid_value}" if highest_bid_value else f"You must bid at least ${listing.starting_bid}"
                    return view_listing(request, listing_id, error)
        else:
            return HttpResponseRedirect(reverse("index"))
    else:
        return view_listing(request, listing_id)


def bid_is_valid(bid, highest, starting):
    return (highest and bid > highest) or (highest == None and bid >= starting)


@login_required
def close_auction(request, listing_id):
    if request.method == "POST":
        listing = Listing.objects.get(pk=listing_id)
        if listing:
            if listing.owner == request.user:
                highest_bid = listing.bids.order_by("-value").first()
                if highest_bid:
                    listing.purchaser = highest_bid.bidder
                    listing.purchase_price = highest_bid.value
                listing.active = False
                listing.save()
    return view_listing(request, listing_id)


@login_required
def add_comment(request, listing_id):
    if request.method == "POST":
        listing = Listing.objects.get(pk=listing_id)
        if listing:
            form = AddCommentForm(request.POST)
            if form.is_valid():
                new_comment = form.save(commit=False)
                new_comment.user = request.user
                new_comment.listing = listing
                new_comment.save()
                return view_listing(request, listing_id)
        else:
            return HttpResponse(reverse("index"))
    else:
        return view_listing(request, listing_id)


def view_categories(request):
    categories = Category.objects.order_by("title").all()
    return render(request, "auctions/categories.html", {
        "categories": categories
    })


def view_category(request, category_id):
    category = Category.objects.get(pk=category_id)
    if category:
        listings = Listing.objects.filter(category=category, active=True)
        return render(request, "auctions/category.html", {
            "category": category,
            "listings": listings,
        })
    else:
        return HttpResponseRedirect(reverse("index"))