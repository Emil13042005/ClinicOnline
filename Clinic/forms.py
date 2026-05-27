from django import forms
from django.core.exceptions import ValidationError
from django.core.validators import MinLengthValidator, MaxLengthValidator
from django.utils.deconstruct import deconstructible

from .models import Category, Room, Clinic


@deconstructible
class RussianValidator:
    ALLOWED_CHARS ="АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЬЫЪЭЮЯабвгдеёжзийклмнопрстуфхцчшщбыъэюя0123456789 - "
    code = 'russian'

    def __init__(self, message=None):
        self.message = message if message else "Должны присутствовать только русские символы, дефис и пробел."

    def __call__(self, value):
        if not (set(value) <= set(self.ALLOWED_CHARS)):
            raise ValidationError(self.message,
                                  code=self.code, params={"value": value})

    def clean_title(self):
        title = self.cleaned_data['title']
        ALLOWED_CHARS ="АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЬЫЪЭЮЯабвгдеёжзийклмнопрстуфхцчшщбыъэюя0123456789- "

        if not (set(title) <= set(ALLOWED_CHARS)):
            raise ValidationError("Должны быть только русские символы, дефис и пробел.")
        return title

class AddPostForm(forms.ModelForm):
    cat = forms.ModelChoiceField(queryset=Category.objects.all(),empty_label='Категория не выбрана',label="Категории")
    room = forms.ModelChoiceField(queryset=Room.objects.all(),empty_label='Кабинет не выбран', required=False, label="Кабинет")

    class Meta:
        model = Clinic
        fields = fields = ['title', 'slug', 'content', 'photo','is_published', 'cat', 'room', 'tags']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-input'}),
            'content': forms.Textarea(attrs={'cols': 60,'rows': 10}),
                }
        labels = {'slug': 'URL'}

    def clean_title(self):
        title = self.cleaned_data['title']
        if len(title) > 50:
            raise ValidationError('Длина превышает 50 символов')
        return title

class UploadFileForm(forms.Form):
    file = forms.FileField(label="Файл")

from django import forms

class FAQForm(forms.Form):
    question = forms.CharField(
        label="Ваш вопрос",
        widget=forms.Textarea(attrs={"rows": 4, "placeholder": "Например: Как записаться к врачу? Какие документы нужны?"}),
        max_length=500,
        help_text="Задайте любой вопрос о работе нашей клиники."
    )