from .views import WeatherAsyncTemplateView
from django.urls import path, re_path
from . import views

urlpatterns = [
    path('', views.about_me, name='about_me'),
    path('about/', views.about_me, name='about_me'),
    path('about/bio/', views.bio, name='bio'),
    path('about/facts/', views.facts, name='facts'),

    path('city/', views.my_city, name='my_city'),
    path('city/info/', views.city_info, name='city_info'),
    path('city/places/', views.city_places, name='city_places'),
    path("weather/", WeatherAsyncTemplateView.as_view(), name="weather"),
    path("history/", views.history_index, name="history"),
    path("history/dates/", views.history_dates, name="history_dates"),
    path("history/facts/", views.history_facts, name="history_facts"),
    path("catalog/", views.catalog_view, name="catalog"),
    
    re_path(r"^[\w\-/]*alex[\w\-/]*$", views.alex_view, name="alex_regex"),
]
