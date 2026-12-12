from django.shortcuts import render
from django.http import HttpResponse
from django.db.models import Avg, Count, Max, Q, Sum
from django.db.models.functions import TruncWeek

METERS_PER_MILE = 1609.344


def index(request):
    if not request.user.is_authenticated:
        return render(request, "analytics.html")


    #gathering metrics from provided activities
    activities = request.user.activities.order_by("-activity_date")
    runs = activities.filter(activity_type__iexact="Run")
    total_distance_meters = runs.aggregate(total=Sum("distance", default=0))["total"]
    total_distance_miles = total_distance_meters / METERS_PER_MILE
    avg_hr_running = runs.aggregate(average=Avg("avg_heart_rate"))["average"]
    avg_hr_all = activities.aggregate(average=Avg("avg_heart_rate"))["average"]
    max_hr = activities.aggregate(max=Max("max_heart_rate"))["max"]

    pace_eligible = Q(distance__gt=0, moving_time__gt=0)

    weekly_summaries = list(
        runs.annotate(week=TruncWeek("activity_date"))
        .values("week")
        .annotate(total_distance=Sum("distance") / METERS_PER_MILE, run_count=Count("pk"))
        .annotate(avg_hr_running=Avg("avg_heart_rate"))
        .annotate(
            pace_distance_meters=Sum("distance", filter=pace_eligible),
            pace_moving_seconds=Sum("moving_time", filter=pace_eligible),
        )
        .order_by("-week")
    )

    for summary in weekly_summaries:
        summary["pace"] = None
        summary["pace_seconds_per_mile"] = None
        if summary["pace_distance_meters"]:
            distance_miles = summary["pace_distance_meters"] / METERS_PER_MILE
            seconds_per_mile = round(summary["pace_moving_seconds"] / distance_miles)
            summary["pace_seconds_per_mile"] = seconds_per_mile
            minutes, seconds = divmod(seconds_per_mile, 60)
            summary["pace"] = f"{minutes}:{seconds:02d}"

    chart_weeks = [
        {
            "week": summary["week"].date().isoformat(),
            "distance_miles": round(summary["total_distance"], 2),
            "avg_hr": summary["avg_hr_running"],
            "pace_seconds_per_mile": summary["pace_seconds_per_mile"],
        }
        for summary in reversed(weekly_summaries)
    ]

    return render(request, "analytics.html", {
        "activities": activities,
        "total_distance_miles": total_distance_miles,
        "avg_hr_running" : avg_hr_running,
        "avg_hr_all" : avg_hr_all,
        "max_hr" : max_hr,
        "weekly_summaries": weekly_summaries,
        "chart_weeks" : chart_weeks,
    })

    #to use a template: return render(request, "home.html")
