from django.contrib import admin
from django.urls import include, path
from students.views import home

urlpatterns = [
    path('', home, name='landing'),
    path('home/', home, name='home'),
    path('admin/', admin.site.urls),
    path('students/', include('students.urls')),
    path('teachers/', include('teacher.urls')),
]
