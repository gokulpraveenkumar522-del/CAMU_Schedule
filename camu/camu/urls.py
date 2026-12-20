from django.contrib import admin
from django.urls import path
from timetable import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.schedule_page, name='schedule'),
    path('schedule.html', views.schedule_page, name='schedule_html'),
]
