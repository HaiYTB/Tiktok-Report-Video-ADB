import uiautomator2 as u2
import cv2

class ADB:
    def __init__(self, serial: str=""):
        self.d = u2.connect(serial) if serial else u2.connect()

    def start_app(self, package: str):
        if not self.d: return None
        return self.d.app_start(package)

    def stop_app(self, package: str):
        if not self.d: return None
        return self.d.app_stop(package)

    def xpath(self, xpath_content: str):
        if not self.d: return None
        return self.d.xpath(xpath_content)

    def find_text(self, text: str):
        if not self.d: return None
        return self.d(text=text)

    def find_image(self, screen_path=None, target_path="file.png", threshold=0.1, target_origin=(1080, 2400)):
        if screen_path:
            screen = cv2.imread(screen_path, cv2.IMREAD_COLOR)
        else:
            if not self.d: return None
            screen = self.d.screenshot(format="opencv")

        target = cv2.imread(target_path, cv2.IMREAD_COLOR)

        if screen is None or target is None:
            print("Không thể đọc ảnh")
            return None

        screen_h, screen_w = screen.shape[:2]
        origin_w, origin_h = target_origin

        if (screen_w > screen_h and origin_w < origin_h) or (screen_w < screen_h and origin_w > origin_h):
            origin_w, origin_h = origin_h, origin_w

        scale = min(screen_w / origin_w, screen_h / origin_h)

        target_resized = cv2.resize(target, (int(target.shape[1] * scale), int(target.shape[0] * scale)), interpolation=cv2.INTER_CUBIC)

        result = cv2.matchTemplate(screen, target_resized, cv2.TM_CCOEFF_NORMED)
        min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(result)
        if max_val >= threshold:
            h, w = target_resized.shape[:2]
            center_x = max_loc[0] + w // 2
            center_y = max_loc[1] + h // 2
            return int(center_x), int(center_y)
        else:
            print("Không tìm thấy ảnh")
            return None

    def click(self, x, y):
        if not self.d: return None
        return self.d.click(x, y)

    def swipe(self, sx, sy, ex, ey, time=0.5):
        if not self.d: return None
        return self.d.swipe(sx, sy, ex, ey, time)

    def send_key(self, content: str, clear: bool=False):
        if not self.d: return None
        return self.d.send_keys(content, clear=clear)

    def hide_keyboard(self):
        if not self.d: return None
        return self.d.hide_keyboard()

    def screenshot(self, output=None):
        if not self.d: return None
        if output:
            return self.d.screenshot(output)
        else:
            return self.d.screenshot(format="opencv")

    def get_device_resolution(self):
        if self.d:
            info = self.d.info
            return info.get("displayWidth"), info.get("displayHeight")
        return None, None

    def dump_xml(self, compressed: bool=False, pretty: bool=True, max_depth: int=50):
        if not self.d: return None
        return self.d.dump_hierarchy(compressed=compressed, pretty=pretty, max_depth=max_depth)

    def open_url(self, url: str):
        return self.d.open_url(url)

