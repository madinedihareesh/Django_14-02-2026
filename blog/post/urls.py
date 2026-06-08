from django.urls import path
from . import views

urlpatterns=[
    path('home/',views.Home,name='home'),
    # path('<id>/',views.sample),
    path('<int:id>/',views.display,name='detail'),
]