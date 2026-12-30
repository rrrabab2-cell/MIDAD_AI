
from django.db import models
from django.conf import settings
from django.core.validators import MinValueValidator


User = settings.AUTH_USER_MODEL


# =========================
# المواد الدراسية
# =========================
class Subject(models.Model):
    user = models.ForeignKey(
        User, on_delete=models.CASCADE,
        verbose_name="المستخدم"
    )
    name = models.CharField(max_length=200,
        verbose_name="اسم المادة")
    created_at = models.DateTimeField(auto_now_add=True,
     verbose_name="تأريخ الإنشاء")
    class Meta:
        verbose_name="مادة دراسية"
        verbose_name_plural="المواد الدراسية"

    def __str__(self):
        return self.name


# =========================
# ترويسات الاختبارات
# =========================
class ExamHeader(models.Model):
    user = models.ForeignKey(
        User, on_delete=models.CASCADE
    )
    header_text = models.TextField(blank=True)
    logo = models.FileField(
        upload_to="headers/logos/", blank=True
    )
    header_image = models.FileField(
        upload_to="headers/images/", blank=True
    )

    def __str__(self):
        return f"ترويسة {self.user}"


# =========================
# الملفات والكتب المرفوعة
# =========================
class StudyDocument(models.Model):
    user = models.ForeignKey(
        User, on_delete=models.CASCADE,
        verbose_name="المستخدم"
    )
    subject = models.ForeignKey(
        Subject,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name="المادة الدراسية"
    )
    title = models.CharField(max_length=255,
    verbose_name="عنوان الكتاب أو الملف")
    file = models.FileField(upload_to="documents/",
    verbose_name="رفع الملف")
    extracted_text = models.TextField(blank=True,
    verbose_name="النص المستخرج")
    created_at = models.DateTimeField(auto_now_add=True,
    verbose_name="تأريخ الإنشاء")
    updated_at = models.DateTimeField(auto_now=True,
    verbose_name="تـأريخ التعديل")
    class Meta:
        verbose_name="كتاب أو ملف"
        verbose_name_plural="الكتب والملفات"

    def __str__(self):
        return self.title


# =========================
# بنك الأسئلة
# =========================
class Question(models.Model):

    QUESTION_TYPES = [
        ("mcq", "اختيار من متعدد"),
        ("true_false", "صح أو خطأ"),
        ("essay", "مقالي"),
        ("fill_blank", "أكمل الفراغ"),
        ("matching", "توصيل"),
        ("other", "أخرى"),
    ]

    DIFFICULTY_LEVELS = [
        ("easy", "سهل"),
        ("medium", "متوسط"),
        ("hard", "صعب"),
    ]

    user = models.ForeignKey(
        User, on_delete=models.CASCADE,
        verbose_name="المستخدم"
    )

    subject = models.ForeignKey(
        Subject,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name="المادة"
    )

    question_text = models.TextField(
        verbose_name="نص السؤال"
    )

    question_type = models.CharField(
        max_length=20,
        choices=QUESTION_TYPES,
        default="mcq",
        verbose_name="نوع السؤال"
    )

    difficulty = models.CharField(
        max_length=10,
        choices=DIFFICULTY_LEVELS,
        default="medium",
        verbose_name="مستوى الصعوبة"
    )

    correct_answer = models.TextField(blank=True,
    verbose_name="الإجابة الصحيحة")

    explanation = models.TextField(blank=True,
    verbose_name="شرح الإجابة")

    image = models.FileField(
        upload_to="questions/images/",
        blank=True,
        verbose_name="صورة السؤال"
    )

    table_data = models.JSONField(
        default=list, blank=True,
        verbose_name="بيانات الجدول"
    )

    drawing_data = models.JSONField(
        default=dict, blank=True,
        verbose_name="بيانات الرسم"
    )

    equations = models.JSONField(
        default=list, blank=True,
        verbose_name="المعادلات"
    )

    points = models.DecimalField(
        max_digits=6,
        decimal_places=2,
        default=1,
        validators=[MinValueValidator(0)],
        verbose_name="درجة السؤال"
    )

    created_at = models.DateTimeField(auto_now_add=True,
    verbose_name="تأريخ الإنشاء")
    updated_at = models.DateTimeField(auto_now=True,
    verbose_name="تأريخ التعديل")
    class Meta:
        verbose_name="سؤال"
        verbose_name_plural="الأسئلة"

    def __str__(self):
        return self.question_text[:60]


# =========================
# مرفقات الأسئلة
# =========================
class QuestionAttachment(models.Model):
    question = models.ForeignKey(
        Question,
        on_delete=models.CASCADE,
        related_name="attachments",
        verbose_name="السؤال"
    )

    file = models.FileField(
        upload_to="questions/attachments/",
        verbose_name="الملف المرفق"
    )

    description = models.CharField(
        max_length=255, blank=True,
        verbose_name="وصف المرفق"
    )
    class Meta:
        verbose_name="مرفق السؤال"
        verbose_name_plural="مرفقات الأسئلة"

    def __str__(self):
        return self.description or "مرفق السؤال"


# =========================
# خيارات الإجابة
# =========================
class QuestionOption(models.Model):
    question = models.ForeignKey(
        Question,
        on_delete=models.CASCADE,
        related_name="options",
        verbose_name="السؤال"
    )

    option_text = models.TextField(
        verbose_name="نص الخيار"
    )
    is_correct = models.BooleanField(default=False,
    verbose_name="هل الخيار صحيح؟")

    equation = models.TextField(blank=True,
    verbose_name="المعادلة")

    image = models.FileField(
        upload_to="questions/options/",
        blank=True,
        verbose_name="صورة الخيار"
    )
    class Meta:
        verbose_name="خيار الإجابة"
        verbose_name_plural="خيارات الإجابة"

    def __str__(self):
        return self.option_text[:40]


# =========================
# الاختبارات
# =========================
class Exam(models.Model):

    STATUS_CHOICES = [
        ("draft", "مسودة"),
        ("final", "نهائي"),
    ]

    user = models.ForeignKey(
        User, on_delete=models.CASCADE,
        verbose_name="المستخدم"
    )

    title = models.CharField(max_length=255,
    verbose_name="عنوان الاختبار")

    subject = models.ForeignKey(
        Subject,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name="المادة"
    )

    header = models.ForeignKey(
        ExamHeader,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name="ترويسة الاختبار"
    )

    instructions = models.TextField(blank=True,
    verbose_name="تعليمات الاختبار")

    duration = models.PositiveIntegerField(default=60,
    verbose_name="مدة الاختبار")

    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default="draft",
        verbose_name="حالة الاختبار"
    )

    show_answers = models.BooleanField(default=False,
    verbose_name="إظهار الإجابات")

    created_at = models.DateTimeField(auto_now_add=True,
    verbose_name="تأريخ الإنشاء")
    updated_at = models.DateTimeField(auto_now=True,
    verbose_name="تأريخ التعديل")
    class Meta:
        verbose_name="اختبار"
        verbose_name_plural = "الاختبارات"

    def __str__(self):
        return self.title


# =========================
# ربط الأسئلة بالاختبارات
# =========================
class ExamQuestion(models.Model):
    exam = models.ForeignKey(
        Exam,
        on_delete=models.CASCADE,
        related_name="exam_questions",
        verbose_name="الاختبار"
    )

    question = models.ForeignKey(
        Question,
        on_delete=models.CASCADE,
        related_name="exam_links",
        verbose_name="السؤال"
    )

    order = models.PositiveIntegerField(default=1,
    verbose_name="ترتيب السؤال")

    points = models.DecimalField(
        max_digits=6,
        decimal_places=2,
        default=1,
        verbose_name="درجة السؤال"
    )

    class Meta:
        ordering = ["order"]
        verbose_name="سؤال الاختبار"
        verbose_name_plural="أسئلة الاختبارات"

    def __str__(self):
        return f"{self.exam} - {self.question}"


# =========================
# إعدادات المستخدم
# =========================
class UserSettings(models.Model):

    THEME_CHOICES = [
        ("light", "نهاري"),
        ("dark", "ليلي"),
    ]

    LANGUAGE_CHOICES =[
    ("ar","العربية"),
    ("en","English"),
    ]
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        verbose_name="المستخدم"
    )

    theme = models.CharField(
        max_length=10,
        choices=THEME_CHOICES,
        default="light",
        verbose_name="مظهر التطبيق"
    )
    language = models.CharField(
        max_length=10,
        choices=LANGUAGE_CHOICES,
        default="ar",
        verbose_name="لغة التطبيق"
    )

    default_duration = models.PositiveIntegerField(
        default=60,
        verbose_name="المدة الافتراضية للاختبار"
    )

    default_header = models.ForeignKey(
        ExamHeader,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name="الترويسة الافتراضية"
    )

    export_format = models.CharField(
        max_length=10,
        choices=[
            ("pdf", "PDF"),
            ("docx", "Word"),
        ],
        default="pdf",
        verbose_name="صيغة التصدير"
    )
    class Meta:
        verbose_name="إعدادات المستخدم"
        verbose_name_plural="إعدادات المستخدمين"
    def __str__(self):
        return f"إعدادات {self.user}"
