import sys
sys.path.insert(0, r'd:\L2\PYTHON\programme')

from core.yt_downloader import YouTubeDownloader
import os

# Test with the same URL from the error
test_url = "https://youtu.be/1lqvX_Ay1Vw?si=a1sEoIwCt4m1ehlN"
test_dir = os.path.expanduser("~/Downloads/test_download")

try:
    downloader = YouTubeDownloader()
    result = downloader.download(test_url, test_dir)
    print(f"\n✓ SUCCESS: {result}")
except Exception as e:
    print(f"\n✗ FAILED: {e}")
