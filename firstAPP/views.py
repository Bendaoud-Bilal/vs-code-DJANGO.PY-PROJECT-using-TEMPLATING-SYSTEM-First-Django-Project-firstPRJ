from django.http import HttpResponse
from django.template import loader
from .models import firstMDL
from django.shortcuts import render


def firstVW(request):
    # template = loader.get_template('firstTMP.html')
    return render(request, "firstTMP.html", {})


def firstVW2(request):
    members = firstMDL.objects.all().values()
    template = loader.get_template("firstTMP2.html")
    context = {
        "members": members,
    }
    return HttpResponse(template.render(context, request))
