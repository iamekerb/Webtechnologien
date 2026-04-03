import django_filters

from .models import Skill, Experience, Project, Link, Education


class SkillFilter(django_filters.FilterSet):
    name = django_filters.CharFilter(lookup_expr="icontains")

    class Meta:
        model = Skill
        fields = ["name"]


class ExperienceFilter(django_filters.FilterSet):
    company = django_filters.CharFilter(lookup_expr="icontains")
    role = django_filters.CharFilter(lookup_expr="icontains")

    class Meta:
        model = Experience
        fields = ["company", "role"]


class ProjectFilter(django_filters.FilterSet):
    title = django_filters.CharFilter(lookup_expr="icontains")

    class Meta:
        model = Project
        fields = ["title"]


class LinkFilter(django_filters.FilterSet):
    description = django_filters.CharFilter(lookup_expr="icontains")

    class Meta:
        model = Link
        fields = ["description"]


class EducationFilter(django_filters.FilterSet):
    institution = django_filters.CharFilter(lookup_expr="icontains")

    class Meta:
        model = Education
        fields = ["institution"]
