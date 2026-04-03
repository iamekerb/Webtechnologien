from django.db.models import Q
from django.shortcuts import render, get_object_or_404   # ①  NEU

from .models import WorkExperience, Project, Education, Tag


def get_subpage_template(subpage_name):
    return subpage_name + ".html"


def index(request):
    return render(request, "index.html", {"subpage": get_subpage_template("about")})


def experience(request):
    experiences = WorkExperience.objects.all().order_by("-start_date")
    return render(
        request,
        "index.html",
        {"experiences": experiences, "subpage": get_subpage_template("experience")},
    )


def education(request):
    educations = Education.objects.all().order_by("-start_date")
    return render(
        request,
        "index.html",
        {"educations": educations, "subpage": get_subpage_template("education")},
    )


def projects(request):
    projects = Project.objects.all()
    return render(
        request,
        "index.html",
        {"projects": projects, "subpage": get_subpage_template("projects")},
    )


# ②  NEU  – Detailansicht für ein einzelnes Projekt
def project_detail(request, project_id):
    project = get_object_or_404(Project, pk=project_id)
    return render(
        request,
        "index.html",  # zentrales Layout bleibt gleich
        {
            "project": project,
            "subpage": get_subpage_template("project_detail"),
        },
    )


def links(request):
    return render(request, "index.html", {"subpage": get_subpage_template("links")})


# ---------- Suche bleibt unverändert ----------
def get_query_conditions(model, query, tags):
    query_conditions = Q()
    tag_conditions = Q()

    if query:
        fields = [f.name for f in model._meta.fields]
        for field in fields:
            query_conditions |= Q(**{f"{field}__icontains": query})

    if tags:
        tag_conditions &= Q(tags__name__in=tags)

    if query and tags:
        conditions = query_conditions & tag_conditions
    elif query:
        conditions = query_conditions
    elif tags:
        conditions = tag_conditions
    else:
        conditions = Q()

    return conditions


def central_search(request):
    query = request.GET.get("query", "")
    tags = request.GET.getlist("tags[]")
    category = request.GET.get("category", "")

    if not (query or tags or category):
        return render(
            request,
            "index.html",
            {
                "subpage": get_subpage_template("search"),
                "results": [],
                "tags": Tag.objects.all(),
            },
        )

    results = []
    category_map = {
        "WorkExperience": (
            WorkExperience,
            get_query_conditions(WorkExperience, query, tags),
        ),
        "Education": (Education, get_query_conditions(Education, query, tags)),
        "Project": (Project, get_query_conditions(Project, query, tags)),
    }

    for cat, (model, conditions) in category_map.items():
        if category in (cat, ""):
            results.extend(model.objects.filter(conditions).distinct())

    context = {
        "projects": [r for r in results if isinstance(r, Project)],
        "experiences": [r for r in results if isinstance(r, WorkExperience)],
        "educations": [r for r in results if isinstance(r, Education)],
        "results": results,
        "tags": Tag.objects.all(),
        "query": query,
        "selected_tags": tags,
        "selected_category": category,
    }

    return render(
        request, "index.html", {"subpage": get_subpage_template("search"), **context}
    )
