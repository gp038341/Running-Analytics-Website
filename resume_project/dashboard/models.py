from django.db import models
from django.conf import settings
#how to show specific models depending on which user is logged in
#from django.contrib.auth.models import Users

# Create your models here.
#example model creation:

# class TodoItem(models.Model):
#     title = models.CharField(max_length=200)
#     completed = models.BooleanField(default=False)

#after this, go to admin.py to register the model
#from .models import TodoItem
#admin.site.register(TodoItem)

#After any change to database models, you need to make migrations
#in terminal: python manage.py makemigrations
#python manage.py migrate

#you can give this model a view by creating a template and adding it to the views file