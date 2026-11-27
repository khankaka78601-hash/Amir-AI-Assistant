import os
import json
import urllib.request
import urllib.error

class AmirAIEngine:

    def __init__(self):
        self.api_key = os.getenv("GEMINI_API_KEY")
        self.model = "gemini-2.5-flash"

    def ask(self, message):

        if not self.api_key:
            return "کلید هوش مصنوعی هنوز تنظیم نشده است."

        url = (
            "https://generativelanguage.googleapis.com/v1beta/models/"
            + self.model + ":generateContent"
        )

        data = {
            "contents": [{
                "parts": [{"text": message}]
            }]
        }

        request = urllib.request.Request(
            url,
            data=json.dumps(data).encode("utf-8"),
            headers={
                "Content-Type": "application/json",
                "x-goog-api-key": self.api_key
            }
        )

        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                result = json.loads(response.read().decode("utf-8"))

            return result["candidates"][0]["content"]["parts"][0]["text"]

        except Exception as error:
            return "خطا در اتصال به هوش مصنوعی: " + str(error)


amir_engine = AmirAIEngine()
