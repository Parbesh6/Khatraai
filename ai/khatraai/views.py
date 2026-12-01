from django.shortcuts import render
from .models import Prompt, Category, Tool

def home(request):

    prompts = Prompt.objects.all()
    categories = Category.objects.all()
    tools = Tool.objects.all()

    context = {
        'prompts': prompts,
        'categories': categories,
        'tools': tools
    }

    return render(request, 'home.html', context)