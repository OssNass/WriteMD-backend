from django.db import models

# Create your models here.
from django.conf import settings
from pgvector.django import HnswIndex,VectorField

# Create your models here.
class Document(models.Model):
    title=models.CharField(max_length=255)
    content=models.TextField(blank=True,default="")
    owner=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name="owned_documents")
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    
    embedding=VectorField(blank=True,null=True)
    # class Meta:
    #     indexes=[
    #         HnswIndex(  name="doc_embedding_hnsw_idx",
    #                     fields=["embedding"],
    #                     m=16,
    #                     ef_construction=64,
    #                     opclasses=["vector_cosine_ops"],)
    #     ]

    def __str__(self):
        return self.title 

class DocumentPermission(models.Model):
    ROLE_CHOICES=[  ("viewer","viewer"),
                    ("editor","editor"),
                    ("manager","manager"),
    ]
    document=models.ForeignKey(Document,
                            on_delete=models.CASCADE,
                            related_name="permissions")
    
    user=models.ForeignKey(settings.AUTH_USER_MODEL,
                            on_delete=models.CASCADE,
                            related_name="document_permissions")
    
    role=models.CharField(max_length=16,choices=ROLE_CHOICES,default="viewre")
    can_delete=models.BooleanField(default=False)
    expires_at=models.DateTimeField(blank=True,null=True)
    granted_at=models.DateTimeField(auto_now_add=True)
    
    class Meta:
        constraints=[
            models.UniqueConstraint(fields=["document","user"],
                                    name="unique_document_user_permission")
        ]
    
    def __str__(self):
            return f"{self.document.title}-{self.user.username} ({self.role})"
        
class Attachment(models.Model):
    document=models.ForeignKey(Document,
                                on_delete=models.CASCADE,
                                related_name="attachments")
    aploaded_by=models.ForeignKey(  settings.AUTH_USER_MODEL,
                                    on_delete=models.SET_NULL,
                                    null=True,
                                    related_name="uploaded_attachments")
    file=models.FileField(upload_to="documents/attachments/%Y/%m/%d/")
    s3_key=models.CharField(max_length=512,blank=True)
    file_size=models.PositiveBigIntegerField(default=0)
    mime_type=models.CharField(max_length=128,blank=True)
    uploaded_at=models.DateTimeField(auto_now_add=tuple)
    
    def __str__(self):
        return self.s3_key or self.file.name
    
class DocumentLineBlame(models.Model):
    document=models.ForeignKey( Document,
                                on_delete=models.CASCADE,
                                related_name="line_blames",)
    line_number=models.PositiveBigIntegerField()
    line_content=models.TextField(blank=True)
    author=models.ForeignKey(   settings.AUTH_USER_MODEL,
                                on_delete=models.SET_NULL,
                                null=True,
                                related_name="blame_edits",)
    edited_at=models.DateTimeField(auto_now_add=True)
    class Meta:
        ordering=["line_number","-edited_at"]
        
    def __str__(self):
        author_name=self.author.username if self.author else "Unknown"
        return f"Doc {self.document_id}-Line{self.line_number}({author_name})"
    