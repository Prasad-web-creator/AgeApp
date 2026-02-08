from django.http import JsonResponse,HttpResponse
import json
from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
def age_validate(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            name = data.get("Uname")
            age = int(data.get("age", 0))
            if age and name :
                if age>=18 :
                    return JsonResponse({"message":f"{name} You are eligible to Vote!"})
                else :
                    return JsonResponse({"message":f"{name} You are not elibible to Vote"})
            else :
                return JsonResponse({"error":"Please enter the all fields"})
        except Exception :
            return JsonResponse({"error":"An Error occurs"})

def home(request):
    return HttpResponse("home buddy")