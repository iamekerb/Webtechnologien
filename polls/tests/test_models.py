from datetime import date
from django.test import TestCase
from polls.models import Tag, WorkExperience


class ModelsTest(TestCase):
    def test_tag_relation(self):
        tag = Tag.objects.create(name="Data Science")
        work_exp = WorkExperience.objects.create(
            company_name="Code Camp Switzerland AG",
            role="Head Teacher",
            start_date=date(2023, 12, 1),
            end_date=date(2025, 5, 1),
            description="Taught programming to children",
        )
        work_exp.tags.add(tag)

        self.assertIn(tag, work_exp.tags.all())

    def test_get_display_name(self):
        work_exp = WorkExperience.objects.create(
            company_name="Eniwa AG",
            role="Intern",
            start_date=date(2025, 7, 1),
            description="Upcoming internship",
        )

        self.assertEqual(work_exp.get_display_name(), "Eniwa AG")

    def test_get_description_without_end_date(self):
        work_exp = WorkExperience.objects.create(
            company_name="Parcandi",
            role="Data Analyst",
            start_date=date(2024, 2, 1),
            description="Worked on smart parking prediction models",
        )

        expected = "Role: Data Analyst, Start Date: 2024-02-01"
        self.assertEqual(work_exp.get_description(), expected)

    def test_get_description_with_end_date(self):
        work_exp = WorkExperience.objects.create(
            company_name="Balmer AG",
            role="Carpenter",
            start_date=date(2017, 8, 1),
            end_date=date(2021, 8, 1),
            description="Apprenticeship in furniture and construction carpentry",
        )

        expected = "Role: Carpenter, Start Date: 2017-08-01, End Date: 2021-08-01"
        self.assertEqual(work_exp.get_description(), expected)
