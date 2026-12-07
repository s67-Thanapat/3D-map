# Digitize a Campus Space — สนามฟุตบอลบนหลังคา มจพ.

โมเดล 3 มิติของ **อาคารปฏิบัติการด้านวิทยาศาสตร์การกีฬา (Sports Science Laboratory Building)**
มหาวิทยาลัยเทคโนโลยีพระจอมเกล้าพระนครเหนือ — สนามฟุตบอลบนหลังคา ชั้นล่างเป็นลานจอดรถ
ใต้อัฒจันทร์มีห้องเก็บของ / KMUTNB Fitness Center / ห้องกิจกรรม พร้อมอาคารรอบ ๆ จาก OpenStreetMap

## ไฟล์
| ไฟล์ | คืออะไร |
|---|---|
| `stadium_kmutnb.glb` | โมเดล glTF 2.0 (binary) — หน่วยเมตร, Y-up, ทุก node มีชื่อ |
| `map.html` | แผนที่ 3 มิติแบบโต้ตอบ (three.js) กดอาคารเพื่อดูข้อมูล, ดูทีละชั้นได้ |
| `preview.html` | ดูโมเดลด้วย `<model-viewer>` |
| `make_stadium.py` | สคริปต์สร้าง `.glb` (Python มาตรฐาน ไม่ต้องติดตั้งอะไรเพิ่ม) |
| `fetch_osm.py` | ดาวน์โหลดข้อมูล OSM ใหม่ลง `data/` |
| `data/` | ข้อมูลอาคาร ถนน คลอง จาก OpenStreetMap |

## สร้างโมเดลใหม่ / เปิดดูในเครื่อง
```bash
python make_stadium.py          # เขียน stadium_kmutnb.glb
python -m http.server 8765      # แล้วเปิด http://localhost:8765/map.html
```

## สเปกตามโจทย์
- Metric scale (1 หน่วย = 1 เมตร), Y-up, scene node ตั้งชื่อครบ
- ตรวจไฟล์ที่ <https://gltf.report> ได้โดยลาก `stadium_kmutnb.glb` ไปวาง

## แหล่งข้อมูล
- รูปทรงผังอาคาร ถนน ชื่ออาคาร: © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright) (ODbL)
- ผังชั้นล่างและรายละเอียดตัวอาคาร: จากรูปถ่ายและภาพที่ผู้ใช้งานจริงวาดทับภาพดาวเทียม — ความสูง ขนาดห้อง และอุปกรณ์เป็นค่าประมาณ
