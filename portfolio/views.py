from django.contrib import messages
from django.shortcuts import render, redirect
from django.views.decorators.http import require_POST
from .models import SiteProfile, Skill, Education, Experience, Project, Certificate, SocialLink, ContactMessage

def home(request):
    context = {
        "profile": SiteProfile.objects.first(),
        "skills": Skill.objects.filter(visible=True),
        "education": Education.objects.filter(visible=True),
        "experiences": Experience.objects.filter(visible=True),
        "projects": Project.objects.filter(visible=True),
        "certificates": Certificate.objects.filter(visible=True),
        "social_links": SocialLink.objects.filter(visible=True),
    }
    return render(request, "portfolio/home.html", context)

@require_POST
def contact(request):
    name = request.POST.get("name", "").strip()
    email = request.POST.get("email", "").strip()
    message = request.POST.get("message", "").strip()
    if name and email and message:
        ContactMessage.objects.create(
            name=name, email=email,
            subject=request.POST.get("subject", "").strip(),
            message=message
        )
        messages.success(request, "Thank you! Your message has been received.")
    else:
        messages.error(request, "Please complete your name, email and message.")
    return redirect("home")
