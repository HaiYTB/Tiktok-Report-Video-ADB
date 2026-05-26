import uiautomator2 as u2
import cv2

class ADB:
    def __init__(self, serial: str=""):
        self.d = u2.connect(serial) if serial else u2.connect()

    def start_app(self, package: str):
        return self.d.app_start(package)

    def stop_app(self, package: str):
        return self.d.app_stop(package)

    def xpath(self, xpath_content: str):
        return self.d.xpath(xpath_content)

    def find_text(self, text: str):
        return self.d(text=text)

    def find_image(self, screen_path=None, target_path="file.png", threshold=0.7):
        if screen_path:
            screen = cv2.imread(screen_path, cv2.IMREAD_COLOR)
        else:
            screen = self.d.screenshot(format="opencv")
        target = cv2.imread(target_path, cv2.IMREAD_COLOR)

        if screen is None or target is None:
            print("Không thể đọc ảnh")
            return None

        h, w = target.shape[:2]

        result = cv2.matchTemplate(screen, target, cv2.TM_CCOEFF_NORMED)
        min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(result)
        if max_val >= threshold:
            center_x = max_loc[0] + w // 2
            center_y = max_loc[1] + h // 2
            return (center_x, center_y)
        else:
            print("Không tìm thấy ảnh")
            return None

    def click(self, x, y):
        return self.d.click(x, y)

    def swipe(self, sx, sy, ex, ey, time=0.5):
        return self.d.swipe(sx, sy, ex, ey, time)

    def send_key(self, content: str, clear: bool=False):
        return self.d.send_keys(content, clear=clear)

    def hide_keyboard(self):
        return self.d.hide_keyboard()

    def screenshot(self, output="file.png"):
        return self.d.screenshot(output, format="opencv")

    def dump_xml(self, compressed: bool=False, pretty: bool=True, max_depth: int=50):
        return self.d.dump_hierarchy(compressed=compressed, pretty=pretty, max_depth=max_depth)

