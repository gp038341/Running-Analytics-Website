"""
URL configuration for StrideWiser project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import include, path
from register import views as v

urlpatterns = [
    #main prefix of URLs are defined here
    path("", include("home.urls")),
    path('admin/', admin.site.urls),
    path('register/', v.register, name = "register"),
    path("dashboard/", include("dashboard.urls")),
    path("upload/", include("upload.urls")),
    path("activities/", include("activities.urls")),
    path("analytics/", include("analytics.urls")),
    #can access already django designed login with 'django.contrib.auth'
    #attempting to render views called login.html, logout.html 
    # (even if they don't exist)
    path("", include("django.contrib.auth.urls"))

]
