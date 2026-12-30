from django.contrib import admin
from .models import (
    Subject, ExamHeader, StudyDocument,
    Question, QuestionAttachment, QuestionOption,
    Exam, ExamQuestion, UserSettings,
)

Subject._meta.verbose_name_plural = "المواد الدراسية"
ExamHeader._meta.verbose_name_plural = "ترويسات الاختبارات"
StudyDocument._meta.verbose_name_plural = "الكتب والملفات"
Question._meta.verbose_name_plural = "بنك الأسئلة"
Exam._meta.verbose_name_plural = "الاختبارات"
UserSettings._meta.verbose_name_plural = "إعدادات المستخدم"


class QuestionOptionInline(admin.TabularInline):
    model = QuestionOption
    extra = 1


class QuestionAttachmentInline(admin.TabularInline):
    model = QuestionAttachment
    extra = 1


class ExamQuestionInline(admin.TabularInline):
    model = ExamQuestion
    extra = 1


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ("name", "user", "created_at")
    search_fields = ("name",)


@admin.register(ExamHeader)
class ExamHeaderAdmin(admin.ModelAdmin):
    list_display = ("user",)


@admin.register(StudyDocument)
class StudyDocumentAdmin(admin.ModelAdmin):
    list_display = ("title", "user", "subject", "created_at")
    search_fields = ("title",)


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = (
        "question_text", "user", "question_type",
        "difficulty", "points",
    )
    list_filter = ("question_type", "difficulty")
    search_fields = ("question_text",)
    inlines = [QuestionOptionInline, QuestionAttachmentInline]


@admin.register(Exam)
class ExamAdmin(admin.ModelAdmin):
    list_display = ("title", "user", "subject", "status", "created_at")
    list_filter = ("status",)
    search_fields = ("title",)
    inlines = [ExamQuestionInline]


@admin.register(UserSettings)
class UserSettingsAdmin(admin.ModelAdmin):
    list_display = ("user", "theme", "default_duration", "export_format")


admin.site.site_header = "لوحة إدارة مِداد"
admin.site.site_title = "مِداد"
admin.site.index_title = "إدارة التطبيق"
