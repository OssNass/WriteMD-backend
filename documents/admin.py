from django.contrib import admin
from .models import Document,DocumentLineBlame,DocumentPermission,Attachment
# Register your models here.
admin.site.register(Document)
admin.site.register(DocumentLineBlame)
admin.site.register(DocumentPermission)
admin.site.register(Attachment)