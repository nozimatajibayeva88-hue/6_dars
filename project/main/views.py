from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse, HttpRequest
from .models import Company, Building

def home(request: HttpRequest):
    companies = Company.objects.all()
    buildings = Building.objects.all()

    context = {
        'company': companies,
        'building': buildings,
    }

    return render(request, 'main/home.html', context)

def company_building(request, company_id):
    company = get_object_or_404(Company, id=company_id)
    buildings = Building.objects.filter(company=company)

    return render(request, 'main/company.html',
                  {
        'company': company,
        'building': buildings,
    }
 )

def building_detail(request, building_id):
    building = get_object_or_404(Building, id=building_id)
    return render(request, 'main/building.html', {'building': building})


