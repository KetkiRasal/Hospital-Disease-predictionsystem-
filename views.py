from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Prediction

@login_required(login_url='/accounts/login/')
def predict_disease(request):
    result = None

    if request.method == "POST":
        fever = int(request.POST.get('fever'))
        cough = int(request.POST.get('cough'))
        headache = int(request.POST.get('headache'))

        if fever > 80 and cough > 20:
            result = "Flu"
        else:
            result = "Normal"


        Prediction.objects.create(
            user=request.user,
            fever=fever,
            cough=cough,
            headache=headache,
            result=result
        )

    return render(request, "predict.html", {"result": result})






