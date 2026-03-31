"""
URL configuration for myproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from home.views import *
from myproject import settings
from django.conf.urls.static import static
from django.contrib.staticfiles.urls import staticfiles_urlpatterns

from vege.views import *
urlpatterns = [
    path('', home, name = 'home'),
    path('admin/', admin.site.urls),
    path('about/', about, name='about'),
    path('login/', login_page, name='login'),
    path('register/', register_page, name='register'),
    path('contact/', contact, name='contact'),
    path('receipes/', receipes, name='receipes'),
    path('logout/', logout_page, name='logout'),
    path('success_page/', success_page, name='success'),
    path('delete_receipe/<int:id>/', delete_receipe, name='delete_receipe'),
    path('students/', get_students, name='get_students'),
    path('see_marks/<student_id>/', see_marks, name='see_marks'),

    path('update_receipe/<int:id>/', update_receipe, name='update_receipe'),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

urlpatterns += staticfiles_urlpatterns()