from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),  # "/" -> shows the upload form
    path("result/", views.result, name="result"),  # /result/ -> displaying result
]
