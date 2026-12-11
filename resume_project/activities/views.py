from django.shortcuts import get_object_or_404, render


def index(request):
    activities = (
        request.user.activities.order_by("-activity_date")
        if request.user.is_authenticated
        else ()
    )
    return render(request, "activities.html", {"activities": activities})


def detail(request, pk):
    if not request.user.is_authenticated:
        return render(request, "activity_detail.html")

    activity = get_object_or_404(request.user.activities.all(), pk=pk)
    return render(request, "activity_detail.html", {"activity": activity})
