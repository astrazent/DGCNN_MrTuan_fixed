from main import app
from pyngrok import ngrok
import threading

# Thêm dòng này để đăng nhập ngrok
ngrok.set_auth_token("310EKCQds7FWeVn030u4at4c4xp_7y3CV3yduxErxnrgwCKNH")

public_url = ngrok.connect(5000)
print(f"App đang chạy tại: {public_url}")

def run_app():
    app.run(port=5000)

threading.Thread(target=run_app).start()
