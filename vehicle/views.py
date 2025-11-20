from django.shortcuts import get_object_or_404, render, redirect
from .models import Vehicle,CustomUser
from django.contrib import messages
from django.contrib.auth.hashers import make_password,check_password
from django.db.models import Q
from django.http import HttpResponse
from openpyxl import Workbook
from openpyxl.drawing.image import Image
from django.conf import settings
import os


# Create your views here.
def is_logged_in(request):
    return request.session.get("logged_in", False)


def vehicle_list(request):
    if not is_logged_in(request):
        return redirect("login")

    vehicles = Vehicle.objects.all()
    query = request.GET.get('search')

    # ---------------- BACKEND VALIDATION ----------------
    if query is not None:  # Search box exists in request
        trimmed = query.strip()

        if trimmed == "" and query != "":
            # Means user typed only spaces → INVALID
            messages.error(request, "Search cannot be blank or spaces only.")
            query = ""   # reset search
        elif trimmed != "":
            # Valid search → apply filter
            vehicles = vehicles.filter(
                Q(vehicle_name__icontains=trimmed) |
                Q(vehicle_owner__icontains=trimmed) |
                Q(registration_number__icontains=trimmed)
            )
    # ----------------------------------------------------

    # Sorting
    sort_by = request.GET.get('sort')
    if sort_by == 'latest':
        vehicles = vehicles.order_by('-id')
    elif sort_by == 'oldest':
        vehicles = vehicles.order_by('id')

    context = {
        'vehicles': vehicles,
        'search_query': query or "",
        'sort_by': sort_by or "",
    }
    return render(request, 'vehicle_list.html', context)


# def vehicle_list(request):
#     if not is_logged_in(request):
#         return redirect("login")
#     vehicles = Vehicle.objects.all()


#     query = request.GET.get('search')
#     if query:
#         vehicles = vehicles.filter(
#            Q(vehicle_name__icontains=query)|
#           Q(vehicle_owner__icontains=query)|
#           Q(registration_number__icontains=query) 
#         )


#     sort_by = request.GET.get('sort')
#     if sort_by == 'latest':
#         vehicles = vehicles.order_by('-id') 
#     elif sort_by == 'oldest':
#         vehicles = vehicles.order_by('id')  



       

#     context = {
#         'vehicles': vehicles,
#         'search_query': query or "",
#         'sort_by': sort_by or "",
#     }
#     return render(request, 'vehicle_list.html', context)




def add_vehicle(request):
    if not is_logged_in(request):
        return redirect("login")
    if request.method == "POST":
        vehicle_owner= request.POST.get("vehicle_owner")
        manufacturer = request.POST.get("manufacturer")
        vehicle_name = request.POST.get("vehicle_name")   
        model = request.POST.get("model")
        registration_number = request.POST.get("registration_number")
        color = request.POST.get("color")

        image = request.FILES.get("image")
        document = request.FILES.get("document")



        errors={}

        if not vehicle_owner :
            errors['vehicle_owner'] = "vehicle Owner is required."

        if not vehicle_name:
            errors['vehicle_name'] = "vehicle name is required."


        if not manufacturer:
            errors['manufacturer'] = "Manufacturer name is required." 

        if not model:
            errors['model'] = "model is required."

        if not registration_number:
            errors['registration_number'] = "registration number is required."


        if not color:
            errors['color'] = "color is required."


        if not image:
            errors['image'] = " vehicle image  is required." 



        if not document:
            errors['document'] = " vehicle document  is required."   


        if errors:
            return render(request, "add_vehicle.html", {
                "errors": errors,
                "vehicle_owner": vehicle_owner,
                "vehicle_name": vehicle_name,
                "manufacturer": manufacturer,
                "model": model,
                "registration_number":registration_number,
                "color":color,
                "image":image,
                "document":document

            })            
                   


            


        Vehicle.objects.create(
            vehicle_owner=vehicle_owner,
            vehicle_name=vehicle_name,
            manufacturer=manufacturer,
            model=model,
            registration_number=registration_number,
            color=color,
            image=image,
            document=document
        )

        return redirect("vehicle_list")
    
    return render(request,"add_vehicle.html")


        


   


# def edit_vehicle(request, id):
#     if not is_logged_in(request):
#         return redirect("login")
#     vehicle = get_object_or_404(Vehicle, id=id)
    

#     if request.method == "POST":
#         vehicle.vehicle_owner= request.POST.get("vehicle_owner","").strip()
#         vehicle.vehicle_name = request.POST.get("vehicle_name", "").strip()
#         vehicle.manufacturer = request.POST.get("manufacturer", "").strip()
#         vehicle.registration_number = request.POST.get("registration_number", "").strip()
#         vehicle.model = request.POST.get("model", "").strip()
#         vehicle.color = request.POST.get("color", "").strip()

        
#         if request.FILES.get("image"):
#             vehicle.image = request.FILES["image"]

        
#         if request.FILES.get("document"):
#             vehicle.document = request.FILES["document"]

#         vehicle.save()
#         return redirect("vehicle_list")

#     return render(request, "edit_vehicle.html", {"vehicle": vehicle})
def edit_vehicle(request, id):
    if not is_logged_in(request):
        return redirect("login")

    vehicle = get_object_or_404(Vehicle, id=id)
    errors = {}

    if request.method == "POST":

        # Collect values
        vehicle_owner = request.POST.get("vehicle_owner", "").strip()
        vehicle_name = request.POST.get("vehicle_name", "").strip()
        manufacturer = request.POST.get("manufacturer", "").strip()
        registration_number = request.POST.get("registration_number", "").strip()
        model = request.POST.get("model", "").strip()
        color = request.POST.get("color", "").strip()

        # ---------- SIMPLE VALIDATION ----------
        if not vehicle_owner:
            errors["vehicle_owner"] = "Vehicle owner cannot be blank."

        if not vehicle_name:
            errors["vehicle_name"] = "Vehicle name cannot be blank."

        if not manufacturer:
            errors["manufacturer"] = "Manufacturer cannot be blank."

        if not registration_number:
            errors["registration_number"] = "Registration number cannot be blank."

        if not model:
            errors["model"] = "Model cannot be blank."

        if not color:
            errors["color"] = "Color cannot be blank."

       
        if registration_number and Vehicle.objects.filter(registration_number=registration_number).exclude(id=id).exists():
            errors["registration_number"] = "Registration number already exists."
       

       
        if errors:
            return render(request, "edit_vehicle.html", {
                "vehicle": vehicle,
                "errors": errors
            })

       
        vehicle.vehicle_owner = vehicle_owner
        vehicle.vehicle_name = vehicle_name
        vehicle.manufacturer = manufacturer
        vehicle.registration_number = registration_number
        vehicle.model = model
        vehicle.color = color

        if request.FILES.get("image"):
            vehicle.image = request.FILES["image"]

        if request.FILES.get("document"):
            vehicle.document = request.FILES["document"]

        vehicle.save()
        return redirect("vehicle_list")

    return render(request, "edit_vehicle.html", {"vehicle": vehicle})





def delete_vehicle(request,id):
    if not is_logged_in(request):
        return redirect("login")
    vehicle= get_object_or_404(Vehicle,id=id)
    vehicle.delete()

    return redirect("vehicle_list")  





def register(request):
    
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        first_name = request.POST.get("first_name", "").strip()
        last_name = request.POST.get("last_name", "").strip()
        email= request.POST.get("email","").strip()
        password = request.POST.get("password", "").strip()
        confirm_password = request.POST.get("confirm_password", "").strip()
        role = request.POST.get("role", "").strip()

        errors = {}

       
        if not username:
            errors['username'] = "Username is required."

        if CustomUser.objects.filter(username=username).exists():
            errors['username'] = "Username already exists."

        if not first_name:
            errors['first_name'] = "First name is required."

        if not last_name:
            errors['last_name'] = "Last name is required."

        if not password:
            errors['password'] = "Password is required."

        if not confirm_password:
            errors['confirm_password'] = "Please confirm your password."

        if password and confirm_password and password != confirm_password:
            errors['confirm_password'] = "Passwords do not match."

        if role not in ["admin", "user", "manager", "guest"]:
            errors['role'] = "Select a valid role."


        if not email:
            errors['email'] ='email is required ' 

        elif CustomUser.objects.filter(email=email).exists():
            errors['email'] = "Email already exists."      

       
        if errors:
            return render(request, "register.html", {
                "errors": errors,
                "username": username,
                "first_name": first_name,
                "last_name": last_name,
                'email':email,
                "role": role
            })

       
        CustomUser.objects.create(
            username=username,
            first_name=first_name,
            last_name=last_name,
            email=email,
            password=make_password(password),
            role=role
        )

        messages.success(request, "Registration successful! You can now login.")
        return redirect("login")

    return render(request, "register.html")







def login(request):
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "").strip()
        role = request.POST.get("role","").strip()

        errors = {}

       
        if not username:
            errors["username"] = "Username is required."

        if not password:
            errors["password"] = "Password is required."

        if not role:
            errors["role"] =  "Role is required"    

        if errors:
            return render(request, "login.html", {"errors": errors})

    
        user = CustomUser.objects.filter(username=username).first()

        if not user:
            return render(request, "login.html", {
                "errors": {"username": "User does not exist."}
            })

    
        if not check_password(password, user.password):
            return render(request, "login.html", {
                "errors": {"password": "Incorrect password."},
                "username": username
            })
        if user.role != role:
            return render(request, "login.html", {
                "errors": {"role": "Please select right role ."},
                "username": username
            })


        request.session["user_id"] = user.id
        request.session["username"] = user.username
        request.session["role"] = user.role
        request.session["logged_in"] = True
        

        messages.success(request, "Login successful!")
        return redirect("vehicle_list")  

    return render(request, "login.html")



def logout(request):
    request.session.flush()  
    return redirect("login")





def download_excel(request):
    vehicles = Vehicle.objects.all()

    wb = Workbook()
    ws = wb.active
    ws.title = "Vehicles"

     
    ws.append(["ID", "Owner", "Name", "Manufacturer", "Model", "Registration", "Color", "Image"])

    
    ws.column_dimensions['H'].width = 18  

    for v in vehicles:
        ws.append([
            v.id, v.vehicle_owner, v.vehicle_name, v.manufacturer,
            v.model, v.registration_number, v.color, ""
        ])

        row_num = ws.max_row

        
        ws.row_dimensions[row_num].height = 60   

        if v.image:
            img_path = os.path.join(settings.MEDIA_ROOT, str(v.image))
            if os.path.exists(img_path):
                img = Image(img_path)
                img.width = 80
                img.height = 80
                ws.add_image(img, f"H{row_num}")

    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )
    response['Content-Disposition'] = 'attachment; filename="vehicles.xlsx"'

    wb.save(response)
    return response

