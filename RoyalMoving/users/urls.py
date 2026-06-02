from django.urls import path
from django.contrib.auth.views import LogoutView
from django.conf import settings # new
from django.conf.urls.static import static # new
from . import views

app_name = 'users' 
 
urlpatterns = [
    path('', views.users, name='users'),
    path('add_user/', views.create_user),
    path('login/', views.LoginUser.as_view(), name='login'),
    #path('logout/', LogoutView.as_view(), name='logout'),
    path('logout/', views.logout_user, name='logout'),
    path('info/<int:id_user>', views.edit_user, name='user_info'),
    path('delete/<int:id_user>', views.delete_user, name='delete_user'),
]
if settings.DEBUG: # new
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)