from decimal import Decimal

from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    pass


class Category(models.Model):
    title = models.CharField(max_length=64)

    class Meta:
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.title


class Listing(models.Model):
    title = models.CharField(max_length=64)
    description = models.TextField()
    starting_bid = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal("0.00"))
    image_url = models.CharField(max_length=256, blank=True, null=True)
    active = models.BooleanField(default=True)
    category = models.ForeignKey(Category, blank=True, null=True, on_delete=models.RESTRICT, related_name="listings")
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name="listings")
    purchaser = models.ForeignKey(User, blank=True, null=True, on_delete=models.RESTRICT, related_name="purchases")
    purchase_price = models.DecimalField(blank=True, null=True, max_digits=10, decimal_places=2)
    watching = models.ManyToManyField(User, blank=True, null=True, related_name="watchlist")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title


class Bid(models.Model):
    value = models.DecimalField(max_digits=10, decimal_places=2)
    bidder = models.ForeignKey(User, on_delete=models.CASCADE, related_name="bids")
    listing = models.ForeignKey(Listing, on_delete=models.CASCADE, related_name="bids")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.value:,.2f}"


class Comment(models.Model):
    body = models.CharField(max_length=2048)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="comments")
    listing = models.ForeignKey(Listing, on_delete=models.CASCADE, related_name="comments")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.body