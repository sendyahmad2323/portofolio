from django.shortcuts import render
from .models import Project, Skill, Experience

def home(request):
    featured_projects = Project.objects.filter(featured=True).order_by('-created_at')[:3]
    skills = Skill.objects.all().order_by('category', 'name')
    recent_experience = Experience.objects.order_by('-start_date').first()
    
    context = {
        'featured_projects': featured_projects,
        'skills': skills,
        'recent_experience': recent_experience,
    }
    return render(request, 'portofolio/home.html', context)


def projects(request):
    all_projects = Project.objects.all().order_by('-created_at')
    context = {'projects': all_projects}
    return render(request, 'portofolio/project.html', context)


def about(request):
    # Kelompokkan skill berdasarkan kategori
    skills_by_category = {}
    for skill in Skill.objects.all().order_by('category', 'name'):
        skills_by_category.setdefault(skill.category, []).append(skill)
    
    experiences = Experience.objects.all().order_by('-start_date')
    
    context = {
        'skills_by_category': skills_by_category,
        'experiences': experiences,
    }
    return render(request, 'portofolio/about.html', context)


def contact(request):
    return render(request, 'portofolio/contact.html')
