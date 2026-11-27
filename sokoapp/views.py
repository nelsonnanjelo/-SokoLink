from django.shortcuts import render, redirect, get_object_or_404
from sokoapp.models import*
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login



def error (request):
    return render(request,'404.html')

def details (request):
    return render(request,'blog-details.html')

def blog (request):
    return render(request,'blog.html')

def index (request): #Form submission
    if request.method=="POST":
        mycontact=Contact(
            name=request.POST['name'],
            email=request.POST['email'],
            subject=request.POST['subject'],
            message=request.POST['message'],

        )
        mycontact.save()
        return redirect('/')
    else:
        return render(request, 'index.html')





def portfolio (request):
    return render(request,'portfolio-details.html')
def service (request):
    return render(request,'service-details.html')
def starter (request):
    return render(request,'starter-page.html')


def show (request): 
    all=Contact.objects.all() #fetches all details from the contact model
    return render(request,'show.html', {"all":all})



def delete (request, id):
    contactinfo=Contact.objects.get(id=id)
    contactinfo.delete()
    return redirect('/show')



def edit(request, id):
    editcontact=get_object_or_404(Contact, id=id)
    if request.method=="POST":
        editcontact.name=request.POST.get('name')
        editcontact.email=request.POST.get('email')
        editcontact.subject=request.POST.get('subject')
        editcontact.message=request.POST.get('message')
        
        editcontact.save()
        return redirect('/show')
    else:
        return render(request, 'edit.html')




def register(request):
    """ Show the registration form """
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        confirm_password = request.POST['confirm_password']

        # Check the password
        if password == confirm_password:
            try:
                user = User.objects.create_user(username=username, password=password)
                user.save()

                messages.success(request, "Account created successfully")
                return redirect('/login')

            except:
                messages.error(request, "Username already exist")

        else:
            messages.error(request, "Passwords do not match")

    return render(request, 'register.html')



def login_user(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        # Check if the user exists
        if user is not None:
            # login(request, user)
            login(request,user)
            messages.success(request, "You are now logged in!")
            # Admin
            if user.is_superuser:
                return redirect('/show')

            # For Normal Users
            return redirect('/index')
        else:
            messages.error(request, "Invalid login credentials")

    return render(request, 'login.html')

#add contact modal
def add_contact(request):
    if request.method=="POST":
        mycontact=Contact(
            name=request.POST['name'],
            email=request.POST['email'],
            subject=request.POST['subject'],
            message=request.POST['message'],

        )
        mycontact.save()
        return redirect('/show')
    else:
        return render(request, 'index.html')

def contact_update(request, id):

    editcontact = get_object_or_404(Contact, id=id)

    if request.method == "POST":

        editcontact.name = request.POST.get('name')
        editcontact.email = request.POST.get('email')
        editcontact.subject = request.POST.get('subject')
        editcontact.message = request.POST.get('message')

        editcontact.save()

        messages.success(request, "Contact updated successfully!")

        return redirect('show')

    return redirect('show')
