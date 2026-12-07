"""
ดาวน์โหลดข้อมูลจริงจาก OpenStreetMap (รูปทรงอาคาร ชื่อ จำนวนชั้น ถนน คลอง)
รอบ ๆ อาคารปฏิบัติการด้านวิทยาศาสตร์การกีฬา มจพ.  → เก็บไว้ในโฟลเดอร์ data/

วิธีใช้:  python fetch_osm.py     (ต้องต่อเน็ต; ถ้าเซิร์ฟเวอร์หลักเต็ม จะลองตัวสำรองให้เอง)
ข้อมูล © OpenStreetMap contributors, ODbL — https://www.openstreetmap.org/copyright
"""
import os
import time
import urllib.parse
import urllib.request

LAT, LON = 13.82265, 100.51211          # ตำแหน่งอาคาร (จาก OSM)
BBOX = "13.8150,100.5080,13.8260,100.5200"
SERVERS = [
    "https://overpass-api.de/api/interpreter",
    "https://maps.mail.ru/osm/tools/overpass/api/interpreter",
    "https://overpass.kumi.systems/api/interpreter",
]
QUERIES = {
    "osm_buildings.json":
        f'[out:json][timeout:60];(way["building"]({BBOX});way["leisure"~"stadium|pitch|track"]({BBOX});'
        f'way["amenity"="university"]({BBOX}););out geom tags;',
    "osm_context.json":
        f'[out:json][timeout:60];(way["highway"](around:400,{LAT},{LON});way["waterway"](around:400,{LAT},{LON});'
        f'way["natural"="water"](around:400,{LAT},{LON});way["landuse"="grass"](around:400,{LAT},{LON});'
        f'way["leisure"="park"](around:400,{LAT},{LON}););out geom tags;',
}

out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
os.makedirs(out_dir, exist_ok=True)
for fname, q in QUERIES.items():
    body = urllib.parse.urlencode({"data": q}).encode()
    for url in SERVERS:
        try:
            req = urllib.request.Request(url, data=body, headers={"User-Agent": "campus-3d-assignment/1.0"})
            data = urllib.request.urlopen(req, timeout=120).read()
            if data.lstrip().startswith(b"{"):
                open(os.path.join(out_dir, fname), "wb").write(data)
                print(f"OK  {fname}  ({len(data) / 1024:.0f} KB) from {url}")
                break
        except Exception as e:  # noqa: BLE001
            print(f"..  {url}: {e}")
        time.sleep(2)
    else:
        print(f"FAIL {fname} — ลองใหม่ภายหลัง")
