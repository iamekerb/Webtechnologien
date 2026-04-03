from datetime import date
from django.test import TestCase, Client
from django.urls import reverse
from polls.models import Tag, WorkExperience, Project, Education


class CentralSearchViewTest(TestCase):
    def setUp(self):
        self.client = Client()

        # Tags
        self.tag_data = Tag.objects.create(name="Data Science")
        self.tag_edu = Tag.objects.create(name="Education")

        # WorkExperience
        self.work_exp_enewa = WorkExperience.objects.create(
            company_name="Eniwa AG",
            role="Internship in Data Analytics",
            start_date=date(2025, 7, 1),
            description="Upcoming internship in data engineering",
        )
        self.work_exp_enewa.tags.add(self.tag_data)

        self.work_exp_codecamp = WorkExperience.objects.create(
            company_name="Code Camp Switzerland AG",
            role="Head Teacher",
            start_date=date(2023, 12, 1),
            description="Taught programming to children",
        )
        self.work_exp_codecamp.tags.add(self.tag_edu)

        # Projects
        self.project_climate = Project.objects.create(
            name="Climate Data Challenge",
            description="Dashboard for climate analysis",
            url="https://climatedata.example.com",
        )
        self.project_climate.tags.add(self.tag_data)

        self.project_parcandi = Project.objects.create(
            name="Parcandi",
            description="Smart parking data project",
            url="https://parcandi.example.com",
        )
        self.project_parcandi.tags.add(self.tag_data)

        # Education
        self.education_fhnw = Education.objects.create(
            institution_name="FHNW",
            degree="BSc Data Science",
            start_date=date(2023, 9, 1),
            description="Focus on ML and AI",
        )
        self.education_fhnw.tags.add(self.tag_data)

        self.education_gibs = Education.objects.create(
            institution_name="GIBS Solothurn",
            degree="Vocational Maturity Certificate",
            start_date=date(2021, 8, 1),
            end_date=date(2022, 8, 1),
            description="Technical maturity certificate",
        )
        self.education_gibs.tags.add(self.tag_edu)

    def test_search_by_query(self):
        response = self.client.get(reverse("search"), {"query": "Internship"})
        self.assertEqual(response.status_code, 200)
        self.assertIn(self.work_exp_enewa, response.context["results"])

    def test_search_by_tag(self):
        response = self.client.get(reverse("search"), {"tags[]": [self.tag_data.name]})
        self.assertEqual(response.status_code, 200)
        self.assertIn(self.work_exp_enewa, response.context["results"])
        self.assertIn(self.project_climate, response.context["results"])
        self.assertIn(self.project_parcandi, response.context["results"])
        self.assertIn(self.education_fhnw, response.context["results"])

    def test_search_by_category_work_experience(self):
        response = self.client.get(reverse("search"), {"category": "WorkExperience"})
        self.assertEqual(response.status_code, 200)
        self.assertIn(self.work_exp_enewa, response.context["results"])
        self.assertIn(self.work_exp_codecamp, response.context["results"])

    def test_search_by_category_project(self):
        response = self.client.get(reverse("search"), {"category": "Project"})
        self.assertEqual(response.status_code, 200)
        self.assertIn(self.project_climate, response.context["results"])
        self.assertIn(self.project_parcandi, response.context["results"])

    def test_search_by_category_education(self):
        response = self.client.get(reverse("search"), {"category": "Education"})
        self.assertEqual(response.status_code, 200)
        self.assertIn(self.education_fhnw, response.context["results"])
        self.assertIn(self.education_gibs, response.context["results"])

    def test_empty_result_for_unmatched_query(self):
        response = self.client.get(reverse("search"), {"query": "NonexistentTerm"})
        self.assertEqual(response.status_code, 200)
        self.assertFalse(response.context["results"])  # Should be empty

    def test_combined_search_query_tag_category(self):
        response = self.client.get(
            reverse("search"),
            {
                "query": "Dashboard",
                "tags[]": [self.tag_data.name],
                "category": "Project",
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn(self.project_climate, response.context["results"])
        self.assertNotIn(self.project_parcandi, response.context["results"])
        self.assertNotIn(self.education_fhnw, response.context["results"])
