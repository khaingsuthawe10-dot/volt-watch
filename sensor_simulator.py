import time, random, urllib.request, json

url = "http://127.0.0.1:8000/api/ingest/"
print("Starting Switchgear Sensor Simulator... Press Ctrl+C to stop.")

while True:
    # တစ်ခါတစ်ရံ အပူချိန် သို့မဟုတ် ဗို့အား မြင့်တက်သည့် အခြေအနေ (Alert) ကို စမ်းသပ်ထုတ်လွှတ်မည်
    is_spike = random.random() < 0.25
    payload = {
        "panel_name": "Main-Switchgear-01",
        "voltage": round(random.uniform(246, 255) if is_spike else random.uniform(225, 235), 1),
        "current": round(random.uniform(40, 85), 1),
        "temperature": round(random.uniform(66, 78) if is_spike else random.uniform(38, 52), 1)
    }
    req = urllib.request.Request(url, data=json.dumps(payload).encode(), headers={"Content-Type": "application/json"})
    try:
        res = urllib.request.urlopen(req)
        print("Sent:", payload, "-> Response:", res.read().decode())
    except Exception as e:
        print("Waiting for server...", e)
    time.sleep(2)
