from django.shortcuts import render


def index(request):
    profile = {
        'name': 'Septian Didit Dwi Cahyo',
        'email': 'diditseptian220@gmail.com',
        'github': 'https://github.com/phunk-pentium-one',
        'location': 'Surabaya, Indonesia',
    }

    skills = {
        'language': [
            {'name': 'Python',     'level': 80, 'icon': '🐍'},
            {'name': 'JavaScript', 'level': 75, 'icon': '⚡'},
            {'name': 'HTML5',      'level': 85, 'icon': '🌐'},
            {'name': 'CSS3',       'level': 82, 'icon': '🎨'},
        ],
        'tool': [
            {'name': 'Kali Linux Tools', 'level': 78, 'icon': '🐉'},
            {'name': 'Terminal / Bash',  'level': 80, 'icon': '💻'},
            {'name': 'Git',              'level': 70, 'icon': '🔀'},
            {'name': 'AI Tools',         'level': 88, 'icon': '🤖'},
        ],
        'os': [
            {'name': 'Linux',   'level': 80, 'icon': '🐧'},
            {'name': 'Windows', 'level': 75, 'icon': '🪟'},
        ],
    }

    return render(request, 'core/index.html', {'profile': profile, 'skills': skills})
