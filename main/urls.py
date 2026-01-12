from django.urls import path
from main.views import index, members


urlpatterns = [
    path('', index, name='index'),
    path('members/', members, name='members')
]