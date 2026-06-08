from django.shortcuts import render
from django.http import HttpResponse,HttpResponseNotFound
from .models import Posts

# Create your views here.

def Home(request):
    posts=Posts.objects.all() ##select * from Posts
    
    return render(request,'post/home.html',{'posts':posts})  ##passing reslut as a context

def display(request,id):
    posts=Posts.objects.all()
    for post in posts:
        if post.id==id:
            return render(request,'post/detail.html',{'post':post})
    else:
        return HttpResponseNotFound(f'the post {id} you requested is not available')


# def sample(request,id):
#     return HttpResponse(id)
