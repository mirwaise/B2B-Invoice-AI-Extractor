from google import genai

client = genai.Client(api_key="AIzaSyDKJ3HGIojHJ6GDIMlEpqzlbeV-dl5Ggco")

print("Checking available models for your account...")
try:
    for m in client.models.list():
        if 'generateContent' in m.supported_actions:
            print(f"AVAILABLE: {m.name}")
except Exception as e:
    print(f"FAILED TO CONNECT: {e}")