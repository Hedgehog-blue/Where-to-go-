from django.shortcuts import render, redirect
from datetime import datetime
import random

SESSION_KEY = "my_places"


def get_places(request):
    return request.session.get(SESSION_KEY, [])


def save_places(request, places):
    request.session[SESSION_KEY] = places


def index(request):
    places = get_places(request)

    if not places:
        demo_places = [
            {
                "name": "Chin Chin",
                "description": "Asian cuisine with sushi, noodles and cozy interior.",
                "kind": "food",
                "location": "Kyiv, Bessarabska Square 7",
                "rating": 5,
                "created": datetime.now().strftime("%Y-%m-%d %H:%M"),
                "photo": "img/chinchin.jpg"
            },
            {
                "name": "Dnipro Riverside Walk",
                "description": "Beautiful view of the river and city skyline.",
                "kind": "walk",
                "location": None,
                "rating": 4,
                "created": datetime.now().strftime("%Y-%m-%d %H:%M"),
                "photo": "img/river.jpg"
            },
            {
                "name": "Bowling Club",
                "description": "Fun with friends, music and snacks.",
                "kind": "fun",
                "location": "Kyiv, Sportyvna Square 2",
                "rating": 3,
                "created": datetime.now().strftime("%Y-%m-%d %H:%M"),
                "photo": "img/bowling.jpg"
            },
        ]
        save_places(request, demo_places)
        places = demo_places

    preview = places[-3:]
    return render(request, "index.html", {"places_preview": preview})



def all_places(request):
    places = get_places(request)
    items = list(enumerate(places))
    items.reverse()

    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        description = request.POST.get("description", "").strip()
        kind = request.POST.get("kind", "food").strip()
        location = request.POST.get("location", "").strip() or None

        errors = {}
        if not name:
            errors["name"] = "Name is required."

        try:
            rating = int(request.POST.get("rating", ""))
            if rating < 1 or rating > 5:
                raise ValueError
        except:
            errors["rating"] = "Rating must be a number from 1 to 5."
            rating = 1

        if errors:
            return render(request, "places_list.html", {
                "items": items,
                "form_errors": errors,
                "form_values": request.POST
            })

        new_place = {
            "name": name,
            "description": description,
            "kind": kind,
            "location": location,
            "rating": rating,
            "created": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "photo": "img/placeholder.jpg"
        }
        places.append(new_place)
        save_places(request, places)
        return redirect("places:all_places")

    return render(request, "places_list.html", {"items": items})


def detail_place(request, place_id):
    places = get_places(request)
    if 0 <= place_id < len(places):
        place = places[place_id]
        return render(request, "place_detail.html", {
            "place": place,
            "place_id": place_id
        })
    return redirect("places:all_places")


def random_place(request):
    places = get_places(request)
    choice = None
    if places:
        weighted = []
        for place in places:
            weighted.extend([place] * int(place.get("rating", 1)))
        choice = random.choice(weighted)

    return render(request, "index.html", {
        "random_place": choice,
        "places_preview": places[-3:] if places else []
    })


def add_place(request):
    return redirect("places:all_places")
