
from django.contrib import admin
from django.urls import include, path
from portal import views
from django.contrib.staticfiles.urls import staticfiles_urlpatterns
from django.conf.urls.static import static
from django.conf import settings


admin.site.site_title = "ZHI Recruitment Portal"
admin.site.site_header = "ZHI Recruitment Portal"
urlpatterns = [
    path('',include('portal.urls')),
    path('admin/', admin.site.urls),

]
urlpatterns += staticfiles_urlpatterns()
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)