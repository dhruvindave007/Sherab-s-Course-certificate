from django.conf import settings
from django.http import HttpResponse
from django.shortcuts import render
from django.template import RequestContext
from .utils import render_mako_template

def render_valid_certificate(request):
    context = {
        "user": {"is_authenticated": True, "id": 1, "username": "demo_user"},
        "accomplishment_user_id": 1,
        "platform_name": "Simulated Open edX",
        "course_title": "Sample Course on Certificate Simulation",
        "certificate_type": "verified",
        "accomplishment_copy_name": "Certificate of Achievement",
        "certificate": {"issue_date": "2025-10-15"},
        "mode": "verified",
        "settings": settings,
        "is_authenticated": True,
    }
    return render_mako_template(request, "certificates/valid.html", context)

