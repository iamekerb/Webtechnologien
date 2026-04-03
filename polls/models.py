from django.db import models


class WorkExperience(models.Model):
    company_name = models.CharField(max_length=100)
    role = models.CharField(max_length=100)
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    description = models.TextField()
    tags = models.ManyToManyField("Tag")

    def get_display_name(self):
        return self.company_name

    """def get_description(self):
        return f"Role: {self.role}, Start Date: {self.start_date.strftime('%Y-%m-%d')}" """

    def get_description(self):
        end = f", End Date: {self.end_date.strftime('%Y-%m-%d')}" if self.end_date else ""
        return f"Role: {self.role}, Start Date: {self.start_date.strftime('%Y-%m-%d')}{end}"

class Project(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    url = models.TextField(null=True, blank=True)
    tags = models.ManyToManyField("Tag")

    def get_display_name(self):
        return self.name

    def get_description(self):
        return f"Description: {self.description}"


class Education(models.Model):
    institution_name = models.CharField(max_length=100)
    degree = models.CharField(max_length=100)
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    grade = models.FloatField(null=True, blank=True)
    description = models.TextField()
    tags = models.ManyToManyField("Tag")

    def get_display_name(self):
        return self.institution_name

    def get_description(self):
        end_date = self.end_date.strftime("%Y-%m-%d") if self.end_date else "Present"
        return f"Degree: {self.degree}, Duration: {self.start_date.strftime('%Y-%m-%d')} - {end_date}"


class Tag(models.Model):
    name = models.CharField(max_length=50)