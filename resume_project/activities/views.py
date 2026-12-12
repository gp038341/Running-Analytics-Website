from django.shortcuts import render


def index(request):
    activities = (
        request.user.activities.order_by("-activity_date")
        if request.user.is_authenticated
        else ()
    )
    return render(request, "activities.html", {"activities": activities})
