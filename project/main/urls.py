from django.urls import path

from .views import home, company_building, building_detail

urlpatterns = [
    path('', home, name='home'),
    path('building', building_detail, name='detail'),
    path('company/<int:company_id>/', views.company_buildings, name='company')
]