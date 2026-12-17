from django.db import models

class SiteProfile(models.Model):
    name = models.CharField(max_length=120, default="Your Name")
    headline = models.CharField(max_length=220, default="Aspiring Software Developer")
    introduction = models.TextField(blank=True, help_text="Short introduction for the hero section.")
    about = models.TextField(blank=True)
    profile_picture = models.ImageField(upload_to="profile/", blank=True, null=True)
    resume = models.FileField(upload_to="resume/", blank=True, null=True)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=40, blank=True)
    location = models.CharField(max_length=120, blank=True)
    available_for_work = models.BooleanField(default=True)
    footer_text = models.CharField(max_length=200, blank=True, default="Thanks for visiting my portfolio.")
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Site profile"
        verbose_name_plural = "Site profile"

    def __str__(self):
        return self.name

class Skill(models.Model):
    name = models.CharField(max_length=80)
    category = models.CharField(max_length=80, default="Technical")
    proficiency = models.PositiveSmallIntegerField(default=75, help_text="Enter 0 to 100.")
    visible = models.BooleanField(default=True)
    order = models.PositiveSmallIntegerField(default=0)
    class Meta:
        ordering = ["order", "name"]
    def __str__(self): return self.name

class Education(models.Model):
    qualification = models.CharField(max_length=150)
    institution = models.CharField(max_length=180)
    period = models.CharField(max_length=80, blank=True, help_text="Example: 2024 - 2028")
    description = models.TextField(blank=True)
    visible = models.BooleanField(default=True)
    order = models.PositiveSmallIntegerField(default=0)
    class Meta: ordering = ["order", "-id"]
    def __str__(self): return f"{self.qualification} - {self.institution}"

class Experience(models.Model):
    role = models.CharField(max_length=150)
    organization = models.CharField(max_length=180)
    period = models.CharField(max_length=80, blank=True)
    description = models.TextField(blank=True)
    visible = models.BooleanField(default=True)
    order = models.PositiveSmallIntegerField(default=0)
    class Meta: ordering = ["order", "-id"]
    def __str__(self): return f"{self.role} - {self.organization}"

class Project(models.Model):
    title = models.CharField(max_length=160)
    category = models.CharField(max_length=100, blank=True)
    description = models.TextField()
    image = models.ImageField(upload_to="projects/", blank=True, null=True)
    technologies = models.CharField(max_length=250, blank=True, help_text="Comma-separated technologies.")
    github_url = models.URLField(blank=True)
    live_url = models.URLField(blank=True)
    featured = models.BooleanField(default=False)
    visible = models.BooleanField(default=True)
    order = models.PositiveSmallIntegerField(default=0)
    class Meta: ordering = ["order", "-id"]
    def __str__(self): return self.title

class Certificate(models.Model):
    title = models.CharField(max_length=180)
    issuer = models.CharField(max_length=160, blank=True)
    issue_date = models.CharField(max_length=50, blank=True)
    image = models.ImageField(upload_to="certificates/", blank=True, null=True)
    credential_url = models.URLField(blank=True)
    visible = models.BooleanField(default=True)
    order = models.PositiveSmallIntegerField(default=0)
    class Meta: ordering = ["order", "-id"]
    def __str__(self): return self.title

class SocialLink(models.Model):
    platform = models.CharField(max_length=60)
    url = models.URLField()
    visible = models.BooleanField(default=True)
    order = models.PositiveSmallIntegerField(default=0)
    class Meta: ordering = ["order", "platform"]
    def __str__(self): return self.platform

class ContactMessage(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    subject = models.CharField(max_length=180, blank=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    read = models.BooleanField(default=False)
    class Meta: ordering = ["-created_at"]
    def __str__(self): return f"{self.name} - {self.created_at:%Y-%m-%d}"
