from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.utils import translation

from .models import UserSettings


def home(request):
    return render(request, "home.html")


@login_required
def settings_page(request):
    user_settings, created = UserSettings.objects.get_or_create(
        user=request.user
    )

    return render(
        request,
        "settings.html",
        {"user_settings": user_settings}
    )


@login_required
@require_POST
def change_language(request):
    language = request.POST.get("language", "ar")

    if language not in ["ar", "en"]:
        return redirect("settings")

    user_settings, created = UserSettings.objects.get_or_create(
        user=request.user
    )

    user_settings.language = language
    user_settings.save(update_fields=["language"])

    translation.activate(language)

    response = redirect("settings")
    response.set_cookie(
        "django_language",
        language,
        max_age=365 * 24 * 60 * 60,
        path="/"
    )

    return response


@login_required
@require_POST
def change_theme(request):
    theme = request.POST.get("theme", "light")

    if theme not in ["light", "dark"]:
        return redirect("settings")

    user_settings, created = UserSettings.objects.get_or_create(
        user=request.user
    )

    user_settings.theme = theme
    user_settings.save(update_fields=["theme"])

    return redirect("settings")