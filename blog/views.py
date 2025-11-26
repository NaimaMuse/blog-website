
from django.core import paginator
from django.shortcuts import render
from blog.models import category,post

# Create your views here.
def home(request):
   featuredposts = post.objects.order_by('-id')[:3]
   post_lists = post.objects.order_by('-id')
   categories = category.objects.order_by('-id')

 # paginator = paginator(post_lists, 2)
  #page = request.GET.get('page')
  #posts = paginator.get_page(page)

   context={
      'featuredposts' : featuredposts,
      'post_lists' : post_lists,
      'categories': categories
   }
   return render(request, 'index.html', context)
   

def categoryview(request):
  cat= category.objects.order_by('-id')
  context = {
     
     'categories':cat
     
      
  }

  return render(request, 'cat.html',context)