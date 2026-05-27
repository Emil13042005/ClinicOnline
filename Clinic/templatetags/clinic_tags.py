from django import template
import Clinic.views as views
from Clinic.models import Category, TagPost


register = template.Library()

@register.simple_tag
def get_menu():
    return views.menu

@register.inclusion_tag('Clinic/list_categories.html')
def show_categories(cat_selected=0):
    cats = Category.objects.all()
    return {"cats": cats, 'cat_selected': cat_selected}


@register.inclusion_tag('Clinic/list_tags.html')
def show_all_tags():
    return {"tags": TagPost.objects.all()}