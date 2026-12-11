from django.urls import path

from . import views

urlpatterns = [
    #suffix of URLs are defined here
    path("", views.index, name="activities"),
    path("<int:pk>/", views.detail, name="activity_detail"),
]
