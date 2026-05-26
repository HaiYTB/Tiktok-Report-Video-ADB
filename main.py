from adb import ADB
from adbutils import adb
from time import sleep
from pathlib import Path
import re

device_list = adb.device_list()

if len(device_list) < 1:
    print("Chưa kết nối ADB")
    exit(1)

for i in range(len(device_list)):
    print(f"    {i+1}. {device_list[i].serial}")

ans = int(input("Chọn máy số mấy: "))
serial = device_list[ans-1].serial

if serial is None:
    print("Máy này không có serial, không thể kết nối ADB")
    exit(1)

link = input("Nhập Link video tiktok cần report: ")

d = ADB(serial)

d.open_url(link)

sleep(3)
d.xpath("//*[contains(@content-desc,'Share video')]").click()
sleep(1)
d.xpath("//*[contains(@content-desc,'Report')]").click()

sleep(2)

live_dump_path = Path("/storage/emulated/0/runtime_report_dump.xml")
live_xml = d.dump_xml()
live_dump_path.write_text(live_xml, encoding="utf-8")
print(f"Đã lưu hierarchy runtime vào: {live_dump_path}")

matches = re.findall(r'bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]".*?content-desc="OFF,undefined"|content-desc="OFF,undefined".*?bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"', live_xml)
circles = []
for match in matches:
    nums = [n for n in match if n]
    if len(nums) == 4:
        x1, y1, x2, y2 = map(int, nums)
        circles.append((x1, y1, x2, y2))

circles = sorted(set(circles), key=lambda b: (b[1], b[0]))

if len(circles) < 9:
    raise RuntimeError(f"Chỉ tìm thấy {len(circles)} vòng tròn report, không đủ 9")

reason_map = {
    "dont_like": 0,
    "violence": 1,
    "hate": 2,
    "sexual": 3,
    "misinfo": 4,
    "fraud": 5,
    "suicide": 6,
    "regulated": 7,
}

reason_key = "search"
x1, y1, x2, y2 = circles[reason_map[reason_key]]
cx = (x1 + x2) // 2
cy = (y1 + y2) // 2
d.click(cx, cy)
print(f"Đã click {reason_key} tại [{x1},{y1}][{x2},{y2}] -> ({cx},{cy})")

sleep(2)

live_xml = d.dump_xml()
live_dump_path.write_text(live_xml, encoding="utf-8")

cta_selectors = [
    '//*[@text="Submit"]',
    '//*[@text="Next"]',
    '//*[contains(@text,"Submit")]',
    '//*[contains(@text,"Next")]',
    '//*[contains(@content-desc,"Submit")]',
    '//*[contains(@content-desc,"Next")]',
]

clicked_cta = False
for selector in cta_selectors:
    node = d.xpath(selector)
    if node.exists:
        node.click()
        print(f"Đã click nút dưới bằng XPath: {selector}")
        clicked_cta = True
        break

if not clicked_cta:
    # d.click(540, 2080)
    print("Không tìm thấy Submit/Next trong runtime dump")
