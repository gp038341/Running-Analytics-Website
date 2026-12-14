from django.shortcuts import render
from django.db.models import F

def index(request):
    activities = (
        request.user.activities.order_by("-activity_date")
        .annotate(distance_miles=F("distance") / 1609.344)
        if request.user.is_authenticated
        else ()
    )
    return render(request, "activities.html", {"activities": activities})
