from datetime import date
from django.test import TestCase, Client
from django.urls import reverse

from polls.models import Tag, WorkExperience, Project, Education


class LoadViewsTest(TestCase):
    def setUp(self):
        self.client = Client()

        # Tags
        self.tag_data = Tag.objects.create(name="Data Science")
        self.tag_edu = Tag.objects.create(name="Education")

        # Work Experiences
        self.exp_enewa = WorkExperience.objects.create(
            company_name="Eniwa AG",
            role="Internship in Data Analytics",
            start_date=date(2025, 7, 1),
            description="Upcoming internship in data engineering",
        )
        self.exp_enewa.tags.add(self.tag_data)

        self.exp_codecamp = WorkExperience.objects.create(
            company_name="Code Camp Switzerland AG",
            role="Head Teacher",
            start_date=date(2023, 12, 1),
            description="Taught children programming languages.",
        )
        self.exp_codecamp.tags.add(self.tag_edu)

        # Projects
        self.project_climate = Project.objects.create(
            name="Climate Data Challenge",
            description="Dashboard and analysis of climate data",
            url="https://climate.example.com",
        )
        self.project_climate.tags.add(self.tag_data)

        self.project_parcandi = Project.objects.create(
            name="Parcandi",
            description="Smart parking prediction system",
            url="https://parcandi.example.com",
        )
        self.project_parcandi.tags.add(self.tag_data)

        # Education
        self.edu_fhnw = Education.objects.create(
            institution_name="FHNW",
            degree="BSc in Data Science",
            start_date=date(2023, 9, 1),
            description="Focus on machine learning and AI",
        )
        self.edu_fhnw.tags.add(self.tag_data)

        self.edu_gibs = Education.objects.create(
            institution_name="GIBS Solothurn",
            degree="Vocational Maturity Certificate",
            start_date=date(2021, 8, 1),
            end_date=date(2022, 8, 1),
            description="Technical secondary school degree",
        )
        self.edu_gibs.tags.add(self.tag_edu)

    def test_experience_view_loads_correctly(self):
        response = self.client.get(reverse("experience"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "experience.html")

        self.assertContains(response, "Eniwa AG")
        self.assertContains(response, "Code Camp Switzerland AG")
        self.assertIn(self.exp_enewa, response.context["experiences"])
        self.assertIn(self.exp_codecamp, response.context["experiences"])

    def test_projects_view_loads_correctly(self):
        response = self.client.get(reverse("projects"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "projects.html")

        self.assertContains(response, "Climate Data Challenge")
        self.assertContains(response, "Parcandi")
        self.assertIn(self.project_climate, response.context["projects"])
        self.assertIn(self.project_parcandi, response.context["projects"])

    def test_education_view_loads_correctly(self):
        response = self.client.get(reverse("education"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "education.html")

        self.assertContains(response, "FHNW")
        self.assertContains(response, "GIBS Solothurn")
        self.assertIn(self.edu_fhnw, response.context["educations"])
        self.assertIn(self.edu_gibs, response.context["educations"])
