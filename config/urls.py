from django.contrib import admin
from django.contrib.sitemaps.views import sitemap
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from core.sitemaps import StaticSitemap, CourseSitemap, SectionSitemap

admin.site.site_header = 'CyberIT Academy idarəetmə'
admin.site.site_title = 'CyberIT Academy'

SITEMAPS = {'static': StaticSitemap, 'courses': CourseSitemap, 'sections': SectionSitemap}

urlpatterns = [
    path('admin/', admin.site.urls),
    path('sitemap.xml', sitemap, {'sitemaps': SITEMAPS}, name='sitemap'),
    path('', include('core.urls')),
    path('', include('sections.urls')),
    path('', include('paths.urls')),
    path('', include('rooms.urls')),
    path('', include('payments.urls')),
    path('accounts/', include('accounts.urls')),
    path('kurslar/', include('courses.urls')),
    path('labs/', include('courses.labs_urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
