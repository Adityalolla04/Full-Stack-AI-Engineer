"""Fictional Dallas food-delivery records shared by lesson examples."""

DALLAS_CENTER = {
    "latitude": 32.7767,
    "longitude": -96.7970,
    "label": "Dallas demo center",
}

CUSTOMER = {
    "name": "Aditya",
    "city": "Dallas",
    "search_query": "hyderabadi dum biryani",
}

RESTAURANTS = [
    {
        "restaurant_id": "rest-copper-saffron",
        "name": "Copper Saffron Kitchen",
        "latitude": 32.7812,
        "longitude": -96.8011,
        "dishes": [
            {
                "dish_id": "dish-copper-hyd-dum",
                "name": "Hyderabadi Dum Biryani",
                "price_cents": 1899,
                "options": ["mild", "medium", "spicy"],
            },
            {
                "dish_id": "dish-copper-paneer",
                "name": "Paneer Biryani",
                "price_cents": 1699,
                "options": ["mild", "medium"],
            },
        ],
    },
    {
        "restaurant_id": "rest-lime-cardamom",
        "name": "Lime & Cardamom House",
        "latitude": 32.7689,
        "longitude": -96.7894,
        "dishes": [
            {
                "dish_id": "dish-lime-hyderabadi",
                "name": "Hyderabadi Chicken Dum Biryani",
                "price_cents": 2099,
                "options": ["medium", "spicy"],
            },
            {
                "dish_id": "dish-lime-veg",
                "name": "Vegetable Dum Biryani",
                "price_cents": 1599,
                "options": ["mild", "medium", "spicy"],
            },
        ],
    },
    {
        "restaurant_id": "rest-monarch-rice",
        "name": "Monarch Rice & Curry",
        "latitude": 32.7901,
        "longitude": -96.7832,
        "dishes": [
            {
                "dish_id": "dish-monarch-dum",
                "name": "Slow-Cooked Hyderabadi Dum Biryani",
                "price_cents": 1999,
                "options": ["medium", "spicy"],
            },
        ],
    },
]
