from django.urls import path
from . import views

urlpatterns = [

    path('', views.login_view,name='login'),

    path('home/', views.home,name='home'),
    
    path('register/', views.register_view, name='register'),

    path('favorites/', views.favorites, name='favorites'),

    path('add-song/', views.add_song, name='add_song'),

    path('edit-song/<int:id>/', views.edit_song, name='edit_song'),

    path('delete-song/<int:id>/', views.delete_song, name='delete_song'),

    path('toggle-favorite/<int:id>/',
         views.toggle_favorite,
         name='toggle_favorite'),

path('login/', views.login_view, name='login'),
path('logout/', views.logout_view, name='logout'),
]