
from . import views
from django.urls import path

urlpatterns = [
    path('',views.homepage),
    path('home',views.homepage),
    path('about',views.aboutpage),
    path('contact',views.contactpage),
    path('contactprocess',views.contactprocess),
    path('thankyou',views.feedback),
    path('cake',views.feedback),
    path('cake/ahmedabad',views.feedback),
    path('cake/rajkot',views.feedback)


    
]