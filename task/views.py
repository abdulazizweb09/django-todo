from django.shortcuts import render,redirect
from .models import *
# Create your views here.
def home(request):
    if request.method=='POST':
        isdone=False
        if request.POST.get('isdone')=='on':
            isdone=True
        Todo.objects.create(
            name=request.POST.get('name'),
            dec=request.POST.get('dec'),
            is_done=isdone,
        ) 

        return redirect('/')




    todo=Todo.objects.all()

    context={
        'todos':todo,
    }

    return render(request ,'index.html',context)


def details(request,id):
    todo=Todo.objects.get(id=id)

    context={
        'todo':todo
    }

    return render(request,'details.html',context)

def delete(request,id):
    todo=Todo.objects.get(id=id)
    todo.delete()

    return redirect('/')

def edit(request,id):
    if request.method == 'POST':
        isdon=False
        if request.POST.get('is_done')=='on':
            isdon=True
        Todo.objects.filter(id=id).update(
            name=request.POST.get('name'),
            dec=request.POST.get('dec'),
            is_done=isdon,
        )
        return redirect('/')



    todo=Todo.objects.get(id=id)

    context={
        'todo':todo
    }

    return render(request,'edit.html',context)