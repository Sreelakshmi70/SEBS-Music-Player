from django.shortcuts import render,redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.shortcuts import get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test


from .models import Song
from .forms import SongForm

def is_admin(user):
    return user.is_staff


def home(request):
    songs = Song.objects.all()
    language = request.GET.get('language')
    if language:
        songs = songs.filter(language=language)

    context = {'songs': songs}
    return render(request,'app/home.html',context)


@login_required
@user_passes_test(is_admin)
def add_song(request):

    if request.method == "POST":

        form = SongForm(request.POST,request.FILES)
        if form.is_valid():
           form.save()
        return redirect('/add-song/')
    else:
      form = SongForm()
      songs = Song.objects.all()
    return render(request,'app/add_song.html',{'form': form,'songs': songs})


def favorites(request):
    songs = Song.objects.filter(liked=True)
    context = {'songs': songs}
    return render(request,'app/favorites.html',context)


def toggle_favorite(request, id):
    song = get_object_or_404(Song, id=id)
    song.liked = not song.liked
    song.save()
    return redirect(request.META.get('HTTP_REFERER'))
@login_required
@user_passes_test(is_admin)
def edit_song(request, id):
    song = Song.objects.get(id=id)
    if request.method == "POST":
        form = SongForm(request.POST,request.FILES,instance=song)
        if form.is_valid():
           form.save()
           return redirect('/add-song/')
    else:
      form = SongForm(instance=song)
    return render(request,'app/edit_song.html',{'form': form})


@login_required
@user_passes_test(is_admin)
def delete_song(request, id):
    song = get_object_or_404(Song, id=id)
    song.delete()
    return redirect('home')

def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request,username=username,password=password)

        # IF LOGIN IS CORRECT
        if user is not None:
           login(request, user)
           return redirect('/home/')

        # IF LOGIN IS WRONG
        else:
           messages.error(request,"Incorrect login info")
    return render(request,'app/login.html')
def register_view(request):

    if request.method == "POST":

        username = request.POST.get('username')

        password = request.POST.get('password')

        # CHECK IF USER EXISTS

        if User.objects.filter(username=username).exists():

            messages.error(request,"Username already exists")

            return redirect('/register/')

        # CREATE NEW USER

        User.objects.create_user(username=username,password=password)

        messages.success(request,"Registration successful")

        return redirect('/')

    return render(request,'app/register.html')

def logout_view(request):
    logout(request)
    return redirect('/')

