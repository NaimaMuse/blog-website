from django.db import models

# Create your models here.
class category(models.Model):
    name =models.CharField(max_length=50,unique=True)
    created = models.DateTimeField(auto_now_add=True)
    created_by = models.IntegerField()


    def __str__(self):
        return self.name
   

class post(models.Model):
            title  =models.CharField(max_length=100)
            slug = models.SlugField(max_length=200)
            Category = models.ForeignKey (category,on_delete=models.CASCADE)
            image = models.ImageField(upload_to='static/imges')
            content = models.TextField()
            puplished = models.BooleanField(default=False)
            tags = models.CharField(max_length=20)
            created = models.DateTimeField(auto_now_add=True)
            created_by = models.IntegerField()

            def __str__(self):
                return self.title
            
              
              
class Meta:
    verbose_name_plural ="categories"
     