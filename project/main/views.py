from django.shortcuts import render, redirect
from django.utils import timezone
from urllib.parse import quote, unquote

def home(request):
    if request.method == 'POST':
        username = request.POST.get('username', '').strip().capitalize()

        if username:
            response = redirect('home')
            response.set_cookie(
                'username',
                quote(username, safe=''),
                max_age=7*24*60*60,
                path='/',
                samesite='Lax'
            )
            return response

    username = unquote(request.COOKIES.get('username', ''))
    theme = request.COOKIES.get('theme', 'light')
    language = request.COOKIES.get('language', 'uk')

    context = {
        'username': username,
        'theme': theme,
        'language': language,
        'visit_time': timezone.localtime(),
    }

    return render(request, 'main/index.html', context)

def change_theme(request, theme):
    if theme not in ['light', 'dark']:
        return redirect('home')

    response = redirect('home')

    response.set_cookie(
        'theme',
        theme,
        max_age=7*24*60*60,
        samesite='Lax'
    )

    return response

def delete_username(request):
    response = redirect('home')
    response.delete_cookie('username')
    return response

from urllib.parse import unquote

def statistics(request):
    username = unquote(request.COOKIES.get('username', ''))
    theme = request.COOKIES.get('theme', 'light')
    language = request.COOKIES.get('language', 'uk')
    visit_count = request.COOKIES.get('visit_count', '0')
    last_visit = request.COOKIES.get('last_visit', 'Поки немає даних')

    context = {
        'username': username,
        'visit_count': visit_count,
        'theme': theme,
        'last_visit': last_visit,
    }

    return render(request, 'main/statistics.html', context)

def rules(request):
    return render(request, 'main/rules.html')

def accept_rules(request):
    response = redirect('home')
    response.set_cookie(
        'accepted_rules',
        'yes',
        max_age=365*24*60*60,
        samesite='Lax'
    )
    return response

def change_language(request, language):
    response = redirect(request.META.get('HTTP_REFERER', 'home'))

    if language in ['uk', 'en']:
        response.set_cookie(
            'language',
            language,
            max_age=365*24*60*60,
            samesite='Lax'
        )

    return response