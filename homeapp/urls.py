from django.contrib import admin
from django.urls import path
from homeapp import views

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', views.home, name='home'),
    path('start/', views.starter, name='start'),
    path('about/', views.about, name='about'),

    path('agentprofile/', views.agentprofile, name='agent-profile'),
    path('agents/', views.agents, name='agents'),

    path('blogdetails/', views.blogdetails, name='blog-details'),
    path('blog/', views.blog, name='blog'),

    path('contact/', views.contact, name='contact'),
    path('privacy/', views.privacy, name='privacy'),

    path('properties/', views.properties, name='properties'),
    path('propertydetails/', views.propertydetails, name='property-details'),

    path('services/', views.services, name='services'),
    path('servicedetails/', views.servicedetails, name='service-details'),

    path('terms/', views.terms, name='terms'),
    path('404/', views.error_404, name='404'),

]