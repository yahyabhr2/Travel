"""Run once: python download_photos.py  (saves the photos in ./images)"""
import os, time, urllib.parse, urllib.request

PHOTOS = {
    "hero": "SidiBou port.jpg",
    "sidi-bou-said": "Sidi Bou Said - Cafe de delices.jpg",
    "ain-draham": "عين دراهم ، تونس.jpg",
    "hammamet": "Hammamet-Sud beach R05.jpg",
    "el-jem": "Amphitheatre of El Djem 01.jpg",
    "tozeur": "Tozeur7.jpg",
    "djerba": "Djerba coast.jpg",
}
BASE = "https://commons.wikimedia.org/wiki/"
folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), "images")
os.makedirs(folder, exist_ok=True)
credits = []
for name, title in PHOTOS.items():
    width = 1600 if name == "hero" else 900
    url = f"{BASE}Special:FilePath/{urllib.parse.quote(title)}?width={width}"
    request = urllib.request.Request(url, headers={"User-Agent": "StudentTravelProject/1.0"})
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            data = response.read()
        with open(os.path.join(folder, name + ".jpg"), "wb") as f:
            f.write(data)
        credits.append(f"{name}: {BASE}File:{urllib.parse.quote(title)}")
        print("OK    ", name)
    except Exception as error:
        print("FAILED", name, error)
    time.sleep(1)
with open(os.path.join(folder, "credits.txt"), "w", encoding="utf-8") as f:
    f.write("\n".join(credits))
