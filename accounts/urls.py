from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name="home"),
    path('doctor/', views.doctor, name="doctor"),
    path('vets/', views.vets, name="vets"),
    path('firstAid/', views.firstAid, name="firstAid"),
   path('contact/', views.contact, name='contact'),
    path('contact-submit/', views.contact_submit, name='contact_submit'),
     path('login/', views.login_view, name="login"),
    path('chatboxPage/', views.chatbox_page, name='chatbox_page'),
    path('chatbox/', views.chatbot, name='chatbox'),
]

