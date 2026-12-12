import csv
from datetime import datetime
from io import StringIO

#django's data validation system
from django.core.exceptions import ValidationError
from django.db import transaction
from django.shortcuts import render
from django.utils import timezone
from django.utils.dateparse import parse_datetime

#importing created data model
from .models import Data

REQUIRED_COLUMNS = {
    "strava_id": "Activity ID",
    "activity_name": "Activity Name",
    "activity_date": "Activity Date",
    "activity_type": "Activity Type",
    "distance": "Distance",
    "moving_time": "Moving Time",
    "elapsed_time": "Elapsed Time",
}
OPTIONAL_COLUMNS = {
    "elevation_gain": "Elevation Gain",
    "avg_heart_rate": "Average Heart Rate",
    "max_heart_rate": "Max Heart Rate",
    "avg_cadence": "Average Cadence",
}


def index(request):
    if not request.user.is_authenticated:
        return render(request, "upload.html")

    context = {}

    if request.method == "POST":
        upload = request.FILES.get("csv_file")
        if upload is None:
            context["error"] = "Choose a CSV file."
        elif upload.size > 5 * 1024 * 1024:
            context["error"] = "Choose a CSV file up to 5 MB."
        else:
            try:
                created, skipped = import_activities(upload, request.user)
            except (UnicodeDecodeError, csv.Error):
                context["error"] = "Upload a valid UTF-8 CSV file."
            except ValidationError as exc:
                context["error"] = " ".join(exc.messages)
            else:
                context["result"] = f"Imported {created} activities. Skipped {skipped} duplicates."

    return render(request, "upload.html", context)


@transaction.atomic
def import_activities(upload, user):
    reader = csv.DictReader(
        StringIO(upload.read().decode("utf-8-sig"), newline=""),
        strict=True,
    )
    missing = set(REQUIRED_COLUMNS.values()) - set(reader.fieldnames or [])
    if missing:
        raise ValidationError(f"Missing columns: {', '.join(sorted(missing))}.")

    created = skipped = 0
    for row in reader:
        if None in row or any(value is None for value in row.values()):
            raise ValidationError(f"CSV line {reader.line_num}: wrong number of columns.")

        values = {field: row[header].strip() for field, header in REQUIRED_COLUMNS.items()}
        values.update({
            field: (row.get(header) or "").strip() or None
            for field, header in OPTIONAL_COLUMNS.items()
        })

        try:
            raw_date = values["activity_date"]
            activity_date = parse_datetime(raw_date)
            if activity_date is None:
                activity_date = datetime.strptime(raw_date, "%b %d, %Y, %I:%M:%S %p")
        except ValueError as exc:
            raise ValidationError(
                f"CSV line {reader.line_num}: invalid Activity Date {raw_date!r}. "
                "Expected an ISO timestamp or a date like Dec 11, 2026, 9:15:00 AM."
            ) from exc

        if timezone.is_naive(activity_date):
            activity_date = timezone.make_aware(activity_date, timezone.get_default_timezone())
        values["activity_date"] = activity_date

        activity = Data(user=user, source="strava", **values)
        try:
            # Let the database uniqueness constraint handle duplicates.
            activity.full_clean(validate_constraints=False)
        except ValidationError as exc:
            details = " ".join(exc.messages)
            raise ValidationError(f"CSV line {reader.line_num}: {details}") from exc

        _, was_created = Data.objects.get_or_create(
            user=user,
            source=activity.source,
            strava_id=activity.strava_id,
            defaults={
                column: getattr(activity, column)
                for column in (*REQUIRED_COLUMNS, *OPTIONAL_COLUMNS)
                if column != "strava_id"
            },
        )
        created += int(was_created)
        skipped += int(not was_created)

    if not created and not skipped:
        raise ValidationError("The CSV contains headers but no activities.")

    return created, skipped
