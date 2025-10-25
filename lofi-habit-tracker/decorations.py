"""Decoration catalog with lofi girl themed items."""

from models import Decoration

# All available decorations in the lofi room
DECORATION_CATALOG = [
    # Furniture (expensive, foundational)
    Decoration(
        id="desk",
        name="Wooden Desk",
        description="A cozy wooden desk to study at",
        cost=50,
        category="furniture",
        emoji="🪑"
    ),
    Decoration(
        id="bookshelf",
        name="Bookshelf",
        description="A tall bookshelf filled with books",
        cost=80,
        category="furniture",
        emoji="📚"
    ),
    Decoration(
        id="window",
        name="City View Window",
        description="A window with a view of the city",
        cost=100,
        category="furniture",
        emoji="🪟"
    ),
    Decoration(
        id="lamp",
        name="Desk Lamp",
        description="Warm lighting for late night studying",
        cost=40,
        category="furniture",
        emoji="💡"
    ),

    # Plants (medium cost, aesthetic)
    Decoration(
        id="succulent",
        name="Small Succulent",
        description="A tiny succulent in a pot",
        cost=20,
        category="plants",
        emoji="🌵"
    ),
    Decoration(
        id="monstera",
        name="Monstera Plant",
        description="A beautiful monstera deliciosa",
        cost=35,
        category="plants",
        emoji="🪴"
    ),
    Decoration(
        id="bonsai",
        name="Bonsai Tree",
        description="A carefully maintained bonsai",
        cost=60,
        category="plants",
        emoji="🌳"
    ),

    # Wall Art (medium cost, personality)
    Decoration(
        id="poster_1",
        name="Music Poster",
        description="A vintage jazz poster",
        cost=25,
        category="wall_art",
        emoji="🎵"
    ),
    Decoration(
        id="poster_2",
        name="Art Print",
        description="An abstract art print",
        cost=30,
        category="wall_art",
        emoji="🖼️"
    ),
    Decoration(
        id="clock",
        name="Wall Clock",
        description="A simple wall clock",
        cost=25,
        category="wall_art",
        emoji="🕐"
    ),
    Decoration(
        id="moon_light",
        name="Moon Night Light",
        description="A crescent moon lamp",
        cost=45,
        category="wall_art",
        emoji="🌙"
    ),

    # Desk Items (cheap, starter items)
    Decoration(
        id="coffee",
        name="Coffee Mug",
        description="A warm cup of coffee",
        cost=10,
        category="desk_items",
        emoji="☕"
    ),
    Decoration(
        id="notebook",
        name="Notebook",
        description="For jotting down thoughts",
        cost=15,
        category="desk_items",
        emoji="📓"
    ),
    Decoration(
        id="headphones",
        name="Headphones",
        description="For listening to lofi beats",
        cost=30,
        category="desk_items",
        emoji="🎧"
    ),
    Decoration(
        id="pencils",
        name="Pencil Holder",
        description="Organized pencils and pens",
        cost=12,
        category="desk_items",
        emoji="✏️"
    ),
    Decoration(
        id="laptop",
        name="Laptop",
        description="Your trusty laptop",
        cost=50,
        category="desk_items",
        emoji="💻"
    ),

    # Pets (expensive, special)
    Decoration(
        id="cat",
        name="Sleepy Cat",
        description="A cat napping on your desk",
        cost=100,
        category="pets",
        emoji="🐱"
    ),

    # Misc cozy items
    Decoration(
        id="tea",
        name="Tea Set",
        description="A calming tea set",
        cost=20,
        category="desk_items",
        emoji="🍵"
    ),
    Decoration(
        id="vinyl",
        name="Vinyl Player",
        description="For playing your favorite records",
        cost=75,
        category="furniture",
        emoji="📻"
    ),
    Decoration(
        id="candle",
        name="Scented Candle",
        description="Creates a relaxing atmosphere",
        cost=18,
        category="desk_items",
        emoji="🕯️"
    ),
    Decoration(
        id="books",
        name="Stack of Books",
        description="Your current reading pile",
        cost=25,
        category="desk_items",
        emoji="📖"
    ),
]


def get_catalog():
    """Get a fresh copy of the decoration catalog."""
    return [
        Decoration(
            id=d.id,
            name=d.name,
            description=d.description,
            cost=d.cost,
            category=d.category,
            emoji=d.emoji
        )
        for d in DECORATION_CATALOG
    ]
