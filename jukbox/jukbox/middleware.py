from django.http import HttpResponse


def health_check(get_response):
    def middleware(request):
        if request.path == "/healthz/" and request.method in {"GET", "HEAD"}:
            return HttpResponse("ok", content_type="text/plain")
        return get_response(request)

    return middleware