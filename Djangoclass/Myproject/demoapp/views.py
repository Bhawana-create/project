from django.shortcuts import render,HttpResponse,redirect

from.models import student_info

# Create your views here.
#logic of backend code
def home(Request):
    ab=student_info.objects.all()

    return render(Request,'index.html',{'show':ab})
def psave(request):
    id=request.POST['id']
    name=request.POST['name']
    email=request.POST['email']
    contactno=request.POST['contactno']
    ab=student_info(id=id,name=name,email=email,contactno=contactno)
    ab.save()
    return redirect('home')