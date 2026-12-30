
from django.urls import path
from . import views

urlpatterns = [
    path(
        "settings/",
        views.settings_page,
        name="settings"
    ),

    path(
        "change-language/",
        views.change_language,
        name="change_language"
    ),
    path(
        "change-theme/",
        views.change_theme,
        name="change_theme"
    ),
]
