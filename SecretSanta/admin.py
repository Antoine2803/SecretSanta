from django.contrib import admin


from .models import Credentials, Pool, Pioche

admin.site.register(Pioche)
admin.site.register(Pool)
admin.site.register(Credentials)