from django.db import models

# Create your models here.
class Prompt(models.Model):
    title = models.CharField(max_length=100)
    prompt_text = models.TextField()
    category= models.ForeignKey('Category', on_delete=models.CASCADE, null=True, blank=True, related_name='prompts')
    tools = models.ForeignKey('Tool', on_delete=models.CASCADE, null=True, blank=True, related_name='prompts')
    image_name = models.ImageField(upload_to="products/", null =True, blank=True)

    def __str__(self):
        return self.title

class Category(models.Model):
    category_name = models.CharField(max_length=100)
    description = models.TextField()
    

    def __str__(self):
        return self.category_name

class Tool(models.Model):
    tool_name = models.CharField(max_length=100)
    best_at = models.TextField()

    def __str__(self):
        return self.tool_name