from django.shortcuts import render , redirect
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.csrf import csrf_exempt
import json



def home(request):
    return render(request, 'home.html')

def doctor(request):
    return render(request, 'doctor.html')

def vets(request):
    return render(request, 'vets.html')

def firstAid(request):
    return render(request, 'firstAid.html')

def contact(request):
    return render(request, 'contact.html')

def chatbox_page(request):
    return render(request, "chatbox.html")


def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')  # login ke baad home page
        else:
            messages.error(request, "Invalid username or password")
    
    return render(request, 'login.html')

# accounts/views.py

@csrf_exempt
def chatbot(request):
    if request.method == "POST":
        data = json.loads(request.body.decode("utf-8"))
        user_message = data.get("message", "")
        category = data.get("category", "human")  # "human" or "animal"

        reply = "I'm not sure about that. Please consult a professional immediately."

        if category == "human":
            if "fever" in user_message.lower():
                reply = "For fever, stay hydrated, rest well, and monitor your temperature. Consult a doctor if it persists."
            elif "headache" in user_message.lower():
                reply = "Take rest, stay hydrated, and consider mild pain relief if needed. See a doctor for severe headache."
            elif "cough" in user_message.lower():
                reply = "Drink warm fluids, rest, and monitor symptoms. Visit a doctor if cough worsens or persists."
            elif "injury" in user_message.lower():
                reply = "Clean the wound, apply antiseptic, and bandage if needed. Seek medical attention for serious injuries."

        elif category == "animal":
            if "vomit" in user_message.lower():
                reply = "Vomiting can be serious. Keep your pet hydrated and see a vet if it continues."
            elif "choking" in user_message.lower():
                reply = "If choking, check airway and perform Heimlich maneuver for pets. Seek vet urgently."
            elif "heatstroke" in user_message.lower():
                reply = "Move to a cool place, give small sips of water, and contact a vet quickly."
            elif "bite" in user_message.lower():
                reply = "Clean the wound, apply antiseptic, and rush to a vet. Wild bites may carry rabies."

        return JsonResponse({"reply": reply})

    return JsonResponse({"reply": "Only POST requests allowed."})



@csrf_exempt
def contact_submit(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        message = request.POST.get("message")
        
        # Yahan aap database me save ya email bhej sakte ho
        # Filhal sirf success response bhej rahe hain
        return JsonResponse({"status": "success", "msg": "Thank you for contacting us!"})
    else:
        return JsonResponse({"status": "error", "msg": "Invalid request method."})