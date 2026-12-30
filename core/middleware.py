
from django.utils import translation


class UserLanguageMiddleware:

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):

        if request.user.is_authenticated:
            language = "ar"

            try:
                language = request.user.usersettings.language
            except Exception:
                pass

            if language in ["ar", "en"]:
                translation.activate(language)

        response = self.get_response(request)

        response.headers["Content-Language"] = translation.get_language()

        return response
