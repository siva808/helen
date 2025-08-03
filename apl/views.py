from django.shortcuts import render
from .models import *
from datetime import datetime
from django.shortcuts import render, redirect

# Create your views here.
def home(request):
    reminders = Reminder.objects.all().order_by('-id')
    return render(request, 'index.html', {'reminders': reminders})

def add_guide(request):
    if request.method == 'POST':
        Guide.objects.create(
            full_name=request.POST['fullName'],
            email=request.POST['email'],
            phone=request.POST['phone'],
            experience=request.POST['experience'],
            id_type=request.POST['idType'],
            id_document=request.FILES.get('idUpload'),
            profile_image=request.FILES.get('profileImage'),
            ai_hint=request.POST.get('aiHint', '')
        )
        return redirect('home')
    return render(request, 'add-new-guide.html')

def add_leader(request):
    if request.method == 'POST':
        TrekLeader.objects.create(
            full_name=request.POST['fullName'],
            email=request.POST['email'],
            phone=request.POST['phone'],
            experience=request.POST['experience'],
            id_type=request.POST['idType'],
            id_document=request.FILES.get('idUpload'),
            profile_image=request.FILES.get('profileImage'),
            ai_hint=request.POST.get('aiHint', '')
        )
        return redirect('home')
    return render(request, 'add-trek-leader.html')

def add_trek(request):
    if request.method == 'POST':
        Trek.objects.create(
            name=request.POST['trekName'],
            description=request.POST['description'],
            trek_image=request.FILES.get('trekImage'),
            ai_hint=request.POST.get('aiHint', '')
        )
        return redirect('home')
    return render(request, 'add-new-trek.html')



def reminder_assessor(request):
    treks = Trek.objects.all()
    leaders = TrekLeader.objects.all()

    if request.method == 'POST':
        # Make sure you handle all fields correctly
        trek = request.POST.get('trek')
        leader = request.POST.get('leader')  # Optional
        experience = request.POST.get('experience')
        deadline_days = request.POST.get('days_to_deadline')
        
        # For testing purposes
        print(f"Trek: {trek}, Leader: {leader}, Exp: {experience}, Deadline: {deadline_days}")

        # Here you can integrate AI or logic as needed

        return redirect('home')

    return render(request, 'reminder-assessor.html', {
        'treks': treks,
        'leaders': leaders
    })


def trek_leader_directory(request):
    leaders = TrekLeader.objects.all()
    return render(request, 'trek-leaders.html', {'leaders': leaders})

def guides(request):
    guides = Guide.objects.all()
    return render(request, 'guides.html', {'guides': guides})