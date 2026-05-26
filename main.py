from adb import ADB
from adbutils import adb
from time import sleep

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

