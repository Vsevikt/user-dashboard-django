from django.utils import timezone

class LastVisitMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)

        response.set_cookie(
            'last_visit',
            timezone.localtime().strftime('%d.%m.%Y %H:%M:%S'),
            max_age=30*24*60*60,
            samesite='Lax'
        )

        return response