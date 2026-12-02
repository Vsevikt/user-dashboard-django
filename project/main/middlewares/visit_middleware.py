from django.utils import timezone

class VisitMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        visit_count = request.COOKIES.get('visit_count', '0')

        try:
            visit_count = int(visit_count)
        except (ValueError, TypeError):
            visit_count = 0

        if request.method == 'GET' and request.path == '/':
            visit_count += 1

        request.visit_count = visit_count

        response = self.get_response(request)

        response.set_cookie(
            'visit_count',
            visit_count,
            max_age=30*24*60*60,
            httponly=True,
            samesite='Lax'
        )

        if request.method == 'GET' and request.path == '/':
            response.set_cookie(
                'last_visit',
                timezone.localtime().strftime('%d.%m.%Y %H:%M:%S'),
                max_age=30*24*60*60,
                samesite='Lax'
            )

        return response