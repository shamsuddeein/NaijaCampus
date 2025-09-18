from django.urls import path
from . import views

# This file maps our URLs to our view functions.
urlpatterns = [
    # e.g., naijacampus.com.ng/
    path('', views.home, name='home'),
    
    # e.g., naijacampus.com.ng/university/university-of-lagos/
    path('university/<slug:slug>/', views.university_detail, name='university_detail'),
    
    # e.g., naijacampus.com.ng/faculty/faculty-of-engineering/
    path('faculty/<slug:slug>/', views.faculty_detail, name='faculty_detail'),

    # e.g., naijacampus.com.ng/department/computer-science/
    path('department/<slug:slug>/', views.department_detail, name='department_detail'),
    # e.g., naijacampus.com.ng/search/?q=engineering
    path('search/', views.search_results, name='search_results'),
]

