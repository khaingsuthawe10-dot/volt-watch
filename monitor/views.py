import json
from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import SensorReading

def dashboard(request):
    return render(request, "dashboard.html")

@csrf_exempt
def ingest_data(request):
    if request.method == "POST":
        data = json.loads(request.body)
        v = float(data.get("voltage", 0))
        c = float(data.get("current", 0))
        t = float(data.get("temperature", 0))
        alert = (v > 245 or v < 210 or t > 65)
        SensorReading.objects.create(
            panel_name=data.get("panel_name", "Main-Switchgear-01"),
            voltage=v, current=c, temperature=t, is_alert=alert
        )
        return JsonResponse({"status": "saved", "alert": alert})
    return JsonResponse({"error": "POST only"}, status=400)

def get_latest_data(request):
    readings = list(SensorReading.objects.order_by("-timestamp")[:15].values())
    readings.reverse()
    for r in readings:
        r["time"] = r["timestamp"].strftime("%H:%M:%S")
    return JsonResponse({"readings": readings})
