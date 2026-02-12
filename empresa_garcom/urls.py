from django.contrib import admin
from django.urls import path, include  # <--- Importe include
from django.conf import settings
from django.conf.urls.static import static
from core.views import HomeView

urlpatterns = [
                  path('admin/', admin.site.urls),
                  path('', HomeView.as_view(), name='home'),

                  # Auth do Django (Login/Logout)
                  path('accounts/', include('django.contrib.auth.urls')),

                  # Nosso cadastro customizado
                  path('usuarios/', include('usuarios.urls')),

                  path('orcamentos/', include('orcamentos.urls')),
              ] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)