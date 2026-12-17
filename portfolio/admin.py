from django.contrib import admin
from .models import SiteProfile, Skill, Education, Experience, Project, Certificate, SocialLink, ContactMessage

admin.site.site_header = "Portfolio Content Manager"
admin.site.site_title = "Portfolio Admin"
admin.site.index_title = "Manage your public portfolio"

@admin.register(SiteProfile)
class SiteProfileAdmin(admin.ModelAdmin):
    fieldsets = (
        ("Identity", {"fields": ("name", "headline", "introduction", "about", "profile_picture", "resume")}),
        ("Contact", {"fields": ("email", "phone", "location", "available_for_work")}),
        ("Footer", {"fields": ("footer_text",)}),
    )
    def has_add_permission(self, request):
        return not SiteProfile.objects.exists()

@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "proficiency", "visible", "order")
    list_editable = ("proficiency", "visible", "order")
    list_filter = ("category", "visible")
    search_fields = ("name",)

@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ("qualification", "institution", "period", "visible", "order")
    list_editable = ("visible", "order")

@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ("role", "organization", "period", "visible", "order")
    list_editable = ("visible", "order")

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "featured", "visible", "order")
    list_editable = ("featured", "visible", "order")
    list_filter = ("featured", "visible", "category")
    search_fields = ("title", "description", "technologies")

@admin.register(Certificate)
class CertificateAdmin(admin.ModelAdmin):
    list_display = ("title", "issuer", "issue_date", "visible", "order")
    list_editable = ("visible", "order")

@admin.register(SocialLink)
class SocialLinkAdmin(admin.ModelAdmin):
    list_display = ("platform", "url", "visible", "order")
    list_editable = ("visible", "order")

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "subject", "created_at", "read")
    list_filter = ("read", "created_at")
    list_editable = ("read",)
    readonly_fields = ("name", "email", "subject", "message", "created_at")
