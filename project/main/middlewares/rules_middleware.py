from django.shortcuts import redirect

class RulesMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        accepted_rules = request.COOKIES.get('accepted_rules')

        if not accepted_rules and request.path not in [
            '/rules/',
            '/accept-rules/',
        ]:
            return redirect('rules')

        return self.get_response(request)