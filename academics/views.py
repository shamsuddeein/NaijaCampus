from django.shortcuts import render, get_object_or_404
from .models import University, Faculty, Department, PastQuestion, ProjectTopic
from django.db.models import Q # Add this import for searching

# Create your views here.
def home(request):
    """
    The view function for the homepage.
    """
    universities = University.objects.all()
    context = {
        'universities': universities
    }
    return render(request, 'academics/home.html', context)


def university_detail(request, slug):
    """
    Shows a single university and all its faculties.
    """
    university = get_object_or_404(University, slug=slug)
    faculties = university.faculty_set.all()
    context = {
        'university': university,
        'faculties': faculties,
    }
    return render(request, 'academics/university_detail.html', context)

def faculty_detail(request, slug):
    """
    Shows details of a single faculty and its departments.
    """
    faculty = get_object_or_404(Faculty, slug=slug)
    departments = faculty.department_set.all()
    context = {
        'faculty': faculty,
        'departments': departments,
    }
    return render(request, 'academics/faculty_detail.html', context)

def department_detail(request, slug):
    """
    Shows details of a single department and all its content.
    """
    department = get_object_or_404(Department, slug=slug)
    past_questions = department.pastquestion_set.all()
    project_topics = department.projecttopic_set.all()
    context = {
        'department': department,
        'past_questions': past_questions,
        'project_topics': project_topics,
    }
    return render(request, 'academics/department_detail.html', context)


def search_results(request):
    """
    Handles the search query from the user and displays the results.
    """
    query = request.GET.get('q', '') # Get the search term from the URL, default to empty string
    results = []
    if query:
        # Search for any university where the name contains the query (case-insensitive)
        results = University.objects.filter(name__icontains=query)

    context = {
        'query': query,
        'results': results,
    }
    return render(request, 'academics/search_results.html', context)

