class UserMiddleware:

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):

        username = request.COOKIES.get('username')
        visits = int(request.COOKIES.get('visits', 0))

        request.username = username
        request.visits = visits + 1

        response = self.get_response(request)

        response.set_cookie(
            'visits',
            request.visits,
            max_age=7 * 24 * 60 * 60,
            samesite='Lax'
        )

        return response
