from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Notice, Download, ContactMessage


def home(request):
    recent_notices = Notice.objects.all()[:3]
    return render(request, 'main/home.html', {
        'recent_notices': recent_notices,
        'page': 'home'
    })


def about(request):
    return render(request, 'main/about.html', {'page': 'about'})


def mission(request):
    return render(request, 'main/mission.html', {'page': 'mission'})


def objectives(request):
    objectives_list = [
        {'number': '01', 'title': 'Academic Excellence', 'icon': '🎓',
         'description': 'Uphold and promote the highest standards of academic integrity and quality in all research, consulting, and teaching endeavours.'},
        {'number': '02', 'title': 'Innovation and Creativity', 'icon': '💡',
         'description': 'Foster an innovative and creative culture within the company and in the larger business and educational sectors.'},
        {'number': '03', 'title': 'Sustainable Development', 'icon': '🌿',
         'description': 'Support sustainable practices through research in environmental sciences, renewable energy, and social development.'},
        {'number': '04', 'title': 'Empowering People and Organisations', 'icon': '🤝',
         'description': 'Provide people, organisations, and communities with improved knowledge, skills, and capabilities through excellent educational programs and training.'},
        {'number': '05', 'title': 'Promoting Interdisciplinary Collaboration', 'icon': '🔗',
         'description': 'Promote cooperation amongst different sectors, industry, and academic disciplines.'},
        {'number': '06', 'title': 'Seeking Global Impact', 'icon': '🌏',
         'description': 'Actively participate in cross-border research collaborations and work with international partners to disseminate research results globally.'},
        {'number': '07', 'title': 'Ethical and Social Responsibility', 'icon': '⚖️',
         'description': 'Maintain integrity, openness, and dedication to the well-being of society in all research and consulting practices.'},
        {'number': '08', 'title': 'Learning and Improvement', 'icon': '📈',
         'description': 'Foster a culture of continuous improvement, modification, and learning by incorporating best practices into daily operations.'},
    ]
    return render(request, 'main/objectives.html', {
        'page': 'objectives',
        'objectives_list': objectives_list
    })


def notices(request):
    all_notices = Notice.objects.all()
    important_notices = Notice.objects.filter(is_important=True)
    return render(request, 'main/notices.html', {
        'all_notices': all_notices,
        'important_notices': important_notices,
        'page': 'notices',
    })


def downloads(request):
    all_downloads = Download.objects.all()
    selected_category = request.GET.get('category', '')
    if selected_category:
        all_downloads = all_downloads.filter(category=selected_category)
    return render(request, 'main/downloads.html', {
        'all_downloads': all_downloads,
        'categories': Download.CATEGORY_CHOICES,
        'selected_category': selected_category,
        'page': 'downloads',
    })


def contact(request):
    if request.method == 'POST':
        ContactMessage.objects.create(
            name=request.POST.get('name'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone', ''),
            subject=request.POST.get('subject'),
            message=request.POST.get('message'),
        )
        messages.success(request, 'Your message has been sent successfully!')
        return redirect('contact')
    return render(request, 'main/contact.html', {'page': 'contact'})
