from django.db import models
from django.utils.text import slugify

# Create your models here.
class University(models.Model):
    """
    Represents an academic institution.
    Example: University of Lagos
    """
    name = models.CharField(max_length=200, unique=True)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    date_created = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = "Universities"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

class Faculty(models.Model):
    """
    Represents a faculty within a university.
    Example: Faculty of Engineering
    """
    name = models.CharField(max_length=200)
    university = models.ForeignKey(University, on_delete=models.CASCADE)
    # ADDED THIS FIELD
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    date_created = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = "Faculties"
        unique_together = ('name', 'university') # Ensures no duplicate faculties in the same university

    def save(self, *args, **kwargs):
        if not self.slug:
            # Create a unique slug for the faculty within the university
            base_slug = slugify(self.name)
            unique_slug = f"{slugify(self.university.name)}-{base_slug}"
            self.slug = unique_slug
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} ({self.university.name})"

class Department(models.Model):
    """
    Represents a department within a faculty.
    Example: Department of Computer Science
    """
    name = models.CharField(max_length=200)
    faculty = models.ForeignKey(Faculty, on_delete=models.CASCADE)
    # ADDED THIS FIELD
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    date_created = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('name', 'faculty') # Ensures no duplicate departments in the same faculty

    def save(self, *args, **kwargs):
        if not self.slug:
             # Create a unique slug for the department within the faculty
            base_slug = slugify(self.name)
            unique_slug = f"{slugify(self.faculty.university.name)}-{slugify(self.faculty.name)}-{base_slug}"
            self.slug = unique_slug
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} ({self.faculty.name})"


class PastQuestion(models.Model):
    """
    Represents a past question paper.
    """
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    course_title = models.CharField(max_length=200)
    year = models.PositiveIntegerField()
    # Allows uploading a PDF file for the question paper.
    file = models.FileField(upload_to='past_questions/')
    date_uploaded = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = "Past Questions"

    def __str__(self):
        return f"{self.course_title} - {self.year} ({self.department.name})"

class ProjectTopic(models.Model):
    """
    Represents a final year project topic.
    """
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    title = models.CharField(max_length=250)
    description = models.TextField(blank=True)
    date_added = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = "Project Topics"

    def __str__(self):
        return self.title

