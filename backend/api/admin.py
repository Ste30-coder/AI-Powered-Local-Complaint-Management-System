from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, Complaint, Department, ResolutionProof

@admin.register(User)
class UserAdmin(BaseUserAdmin):
    fieldsets = BaseUserAdmin.fieldsets + (
        ('CivicAI Role', {'fields': ('is_authority', 'phone_number')}),
    )
    list_display = ('username', 'email', 'is_authority', 'is_staff')
    list_filter = ('is_authority', 'is_staff')

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'description')
    search_fields = ('name',)

@admin.register(Complaint)
class ComplaintAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'department', 'status', 'priority_score', 'votes', 'yolo_verified', 'created_at')
    list_filter = ('status', 'department', 'yolo_verified')
    search_fields = ('description',)
    readonly_fields = ('priority_score', 'sentiment_score', 'yolo_labels', 'yolo_verified', 'votes')

@admin.register(ResolutionProof)
class ResolutionProofAdmin(admin.ModelAdmin):
    list_display = ('complaint', 'resolved_by', 'resolved_at')
