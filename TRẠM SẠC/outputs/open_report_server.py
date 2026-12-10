from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import os
import shutil
import subprocess
import webbrowser

ROOT = Path(__file__).resolve().parent.parent
REPORT = "/outputs/Bao_cao_truc_quan_tram_sac_TP_HCM.html"
Handler = partial(SimpleHTTPRequestHandler, directory=str(ROOT))
server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
url = f"http://127.0.0.1:{server.server_address[1]}{REPORT}"
print("Đang mở báo cáo:", url)
print("Máy chủ chỉ chạy trên máy này. Đóng cửa sổ này hoặc nhấn Ctrl+C để dừng.")
chrome_candidates = [
    Path(os.environ.get("PROGRAMFILES", "C:/Program Files")) / "Google/Chrome/Application/chrome.exe",
    Path(os.environ.get("PROGRAMFILES(X86)", "C:/Program Files (x86)")) / "Google/Chrome/Application/chrome.exe",
    Path(os.environ.get("LOCALAPPDATA", "")) / "Google/Chrome/Application/chrome.exe",
]
chrome = next((candidate for candidate in chrome_candidates if candidate.is_file()), None)
chrome = chrome or (Path(shutil.which("chrome.exe")) if shutil.which("chrome.exe") else None)
if chrome:
    subprocess.Popen([str(chrome), url])
else:
    webbrowser.open(url)
try:
    server.serve_forever()
except KeyboardInterrupt:
    print("\nĐã dừng máy chủ báo cáo.")
finally:
    server.server_close()
