#ex2 จงหา Library สำหรับทำการดึงไฟล์วิดีโอจาก URL Link ที่เราระบุ
import requests

url = "https://download.samplelib.com/mp4/sample-10s.mp4"

r = requests.get(url)

with open("video.mp4", "wb") as f:
    f.write(r.content)

print("Download complete")
