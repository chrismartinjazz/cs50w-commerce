# Commerce

## Users

chris | chrismartinjazz@gmail.com | password

## Specification

Complete the implementation of your auction site. You must fulfill the following requirements:

- [x] Models: Your application should have at least three models in addition to the User model: one for auction listings, one for bids, and one for comments made on auction listings. It’s up to you to decide what fields each model should have, and what the types of those fields should be. You may have additional models if you would like.
- [x] Create Listing: Users should be able to visit a page to create a new listing. They should be able to specify a title for the listing, a text-based description, and what the starting bid should be. Users should also optionally be able to provide a URL for an image for the listing and/or a category (e.g. Fashion, Toys, Electronics, Home, etc.).
- [x] Active Listings Page: The default route of your web application should let users view all of the currently active auction listings. For each active listing, this page should display (at minimum) the title, description, current price, and photo (if one exists for the listing).
- [x] Listing Page: Clicking on a listing should take users to a page specific to that listing. On that page, users should be able to view all details about the listing, including the current price for the listing.
  - [x] If the user is signed in, the user should be able to add the item to their “Watchlist.” If the item is already on the watchlist, the user should be able to remove it.
  - [x] If the user is signed in, the user should be able to bid on the item. The bid must be at least as large as the starting bid, and must be greater than any other bids that have been placed (if any). If the bid doesn’t meet those criteria, the user should be presented with an error.
  - [x] If the user is signed in and is the one who created the listing, the user should have the ability to “close” the auction from this page, which makes the highest bidder the winner of the auction and makes the listing no longer active.
  - [x] If a user is signed in on a closed listing page, and the user has won that auction, the page should say so.
  - [x] Users who are signed in should be able to add comments to the listing page. The listing page should display all comments that have been made on the listing.
- [x] Watchlist: Users who are signed in should be able to visit a Watchlist page, which should display all of the listings that a user has added to their watchlist. Clicking on any of those listings should take the user to that listing’s page.
- [x] Categories: Users should be able to visit a page that displays a list of all listing categories. Clicking on the name of any category should take the user to a page that displays all of the active listings in that category.
- [x] Django Admin Interface: Via the Django admin interface, a site administrator should be able to view, add, edit, and delete any listings, comments, and bids made on the site.

Additional specs (from images, and own thoughts)
- [x] Index shows when item was added
- [x] Index shows a list of "auction completed" items at the bottom (different format)
- [ ] Listing page shows:
  - Count of bids
  - If signed in user's bid is the current bid
  - Details including who posted, when posted, category

## Hints

- To create a superuser account that can access Django’s admin interface, run python manage.py createsuperuser.
  - admin
  - chrismartinjazz@gmail.com
  - password
- See Django’s Model field reference for possible field types for your Django model.
- You’ll likely need to create some Django forms for various parts of this web application.
- Adding the @login_required decorator on top of any view will ensure that only a user who is logged in can access that view.
- You’re welcome to modify the CSS as much as you’d like, to make the website your own! Some sample screenshots are shown at the top of this page. These are meant only to be examples: your application need not be aesthetically the same as the screenshots here (you’re encouraged to be creative!).

## Models

- User
  - has_and_belongs_to_many listings as watchlist

- Listing
  - title (short text)
  - description (long text)
  - starting_bid (Django money type)
  - image_url (short text)
  - active (boolean)
  - belongs_to category (category_id)
  - belongs_to owner (user_id)
  - has_and_belongs_to_many users as watchlist

- Bid
  - value (Django money type)
  - belongs_to bidder (user_id)
  - belongs_to listing (listing_id)

- Comment
  - body (long text)
  - belongs_to user (user_id)
  - belongs_to listing (user_id)
  - (use id to sort rather than posting date/time)

- Category
  - title

Use the has_and_belongs_to_many pattern shown in lecture.

## Data

### Category

- Fashion
- Toys
- Electronics
- Home

### User

- admin (password)
- chris (password)
- jon (winter-is-coming)
- sansa (winter-is-coming)
- ned (winter-is-coming)

### Listing

- "title": "Vintage 1990s Mechanical Keyboard",
  - "description": "Classic beige mechanical keyboard with tactile clicky switches. Fully cleaned, tested, and includes a PS/2 to USB adapter.",
  - "starting_bid": 45.00,
  - "image_url": "https://images.unsplash.com/photo-1587829741301-dc798b83add3?auto=format&fit=crop&w=800&q=80",
  - "category": "Electronics",
  - "owner": "chris"

- "title": "Hand-Carved Direwolf Wooden Figurine",
  - "description": "Solid oak tabletop sculpture, roughly 8 inches tall, finished with natural beeswax. Great desk or bookshelf piece.",
  - "starting_bid": 30.00,
  - "image_url": "https://images.unsplash.com/photo-1513519245088-0e12902e5a38?auto=format&fit=crop&w=800&q=80",
  - "category": "Home",
  - "owner": "ned"

- "title": "Heavyweight Shearling Winter Coat",
  - "description": "Dark charcoal wool-blend coat with faux-shearling lining. Size Medium, worn only twice, no tears or stains.",
  - "starting_bid": 85.00,
  - "image_url": "https://images.unsplash.com/photo-1539533018447-63fcce2678e3?auto=format&fit=crop&w=800&q=80",
  - "category": "Fashion",
  - "owner": "sansa"

- "title": "1980s Die-Cast Space Shuttle Set",
  - "description": "Original metal toy shuttle with detachable booster rockets. Minor paint wear on the nose cone from normal play.",
  - "starting_bid": 25.00,
  - "image_url": "https://images.unsplash.com/photo-1517976487492-5750f3195933?auto=format&fit=crop&w=800&q=80",
  - "category": "Toys",
  - "owner": "jon"

- "title": "Brass Pour-Over Coffee Dripper Stand",
  - "description": "Minimalist solid brass stand with a walnut base. Fits standard ceramic cones and carafes.",
  - "starting_bid": 35.00,
  - "image_url": "https://images.unsplash.com/photo-1544787219-7f47ccb76574?auto=format&fit=crop&w=800&q=80",
  - "category": "Home",
  - "owner": "chris"

- "title": "Retro Handheld Game Console (Working)",
  - "description": "Original grey handheld console with clear screen lens and intact battery cover. Includes one puzzle cartridge.",
  - "starting_bid": 60.00,
  - "image_url": "https://images.unsplash.com/photo-1531525645387-7f14be1bdbbd?auto=format&fit=crop&w=800&q=80",
  - "category": "Toys",
  - "owner": "sansa"
  
### Bid

- "listing": "Vintage 1990s Mechanical Keyboard"
  - "bidder": "jon",
  - "value": 50.00,

- "listing": "Vintage 1990s Mechanical Keyboard"
  - "bidder": "sansa",
  - "value": 55.00,

- "listing": "Hand-Carved Direwolf Wooden Figurine"
  - "bidder": "chris",
  - "value": 35.00,

- "listing": "Heavyweight Shearling Winter Coat"
  - "bidder": "ned",
  - "value": 90.00,

- "listing": "Heavyweight Shearling Winter Coat"
  - "bidder": "chris",
  - "value": 105.00,

- "listing": "1980s Die-Cast Space Shuttle Set"
  - "bidder": "sansa",
  - "value": 28.00,

- "listing": "Brass Pour-Over Coffee Dripper Stand"
  - "bidder": "jon",
  - "value": 40.00,

- "listing": "Retro Handheld Game Console (Working)"
  - "bidder "ned",
  - "value": 45.00
  
### Comment

- "listing": "Vintage 1990s Mechanical Keyboard"
  - "user": "jon",
  - "body": "Do you know which switch type this uses—Alps or Cherry MX?",

- "listing": "Vintage 1990s Mechanical Keyboard"
  - "user": "chris",
  - "body": "Just checked the keycaps—they are tactile white Alps switches!",

- "listing": "Heavyweight Shearling Winter Coat"
  - "user": "ned",
  - "body": "Is this coat heavy enough for sub-zero temperatures?",

- "listing": "Heavyweight Shearling Winter Coat"
  - "user": "sansa",
  - "body": "Yes, easily. It handles snow and wind without needing heavy layers underneath.",

- "listing": "Retro Handheld Game Console (Working)"
  - "user": "chris",
  - "body": "Does the battery compartment have any corrosion?",

- "listing": "Hand-Carved Direwolf Wooden Figurine"
  - "user": "jon",
  - "body": "The grain on that oak carving looks awesome.",

## Listing Page

Product Image on left.

Product Information on right.
Title
Description
Highest bid / No bids yet

...if authenticated and didn't create the listing:
Add to / Remove from watchlist button (--> 'toggle_watchlist')
$..... Bid button (--> 'place_bid')

...if authenticated and created the listing:
Close Auction button (--> 'close_auction')

... Comment (--> 'add_comment')

- Comment 1
- Comment 2
- Comment 3...

## Screencast

- Sign in as Jon Snow
- Show Listings page, highlight Bids and Comments
- Add a new item:
  - Title: Longclaw Sword
  - Description: A Valyrian steel bastard sword that was the ancestral weapon of House Mormont for five centuries.
  - Starting Bid: $50
  - Image url: https://images.unsplash.com/photo-1774812855895-7f05397e6df2?q=80&w=1006&auto=format&fit=crop&ixlib=rb-4.1.0&ixid=NHwxMjA3fDA%3D
  - Category: Home
- Log out, and log back in as Sansa Stark
- Visit Active Listings page and the Longclaw Sword item
- Add a comment: "Wow, this sword looks really cool! It would look great in the throneroom."
- Attempt to bid less than the minimum bid, show the error
- Bid more than the minimum bid, show that the new bid is captured
- Log out, and log back in as Jon Snow
- Visit Active Listings page and the Longclaw Sword item
- Add a comment: "Yes, I'm sad to part with it, but it's time to move on!"
- Close the Auction, show that the page now indicates Auction is closed
- Log out, and log back in as Sansa Stark
- Visit Closed Listings at bottom of Active Listings page and view the Longclaw Sword item, showing that it indicates her purchase
- Visit Watchlist page, and navigate to a watched item. Add and remove it from Watchlist.
- Visit Admin console, demonstrate viewing and editing listings, comments, bids.