from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("experience/", views.experience, name="experience"),
    path("education/", views.education, name="education"),
    path("projects/", views.projects, name="projects"),
    # ▼ NEU: Detail-Route – wir nehmen einfach die id
    path("projects/<int:project_id>/", views.project_detail, name="project_detail"),
    path("search/", views.central_search, name="search"),
]
