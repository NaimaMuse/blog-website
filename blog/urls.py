from django.urls import path
from blog .views import home,categoryview
urlpatterns = [
    path('',home,name="home" ),
    path('cat/',categoryview,name='cat')
]