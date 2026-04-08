import sys
sys.path.insert(0, r'd:\L2\PYTHON\programme')

from core.yt_downloader import YouTubeDownloader, FFMPEG_PATH
import os

print(f"FFMPEG_PATH: {FFMPEG_PATH}")
print(f"FFMPEG available: {FFMPEG_PATH is not None}\n")

# Test with the same URL
test_url = "https://youtu.be/1lqvX_Ay1Vw?si=a1sEoIwCt4m1ehlN"
test_dir = os.path.expanduser("~/Downloads/test_download")

try:
    print("Starting download...")
    downloader = YouTubeDownloader()
    result = downloader.download(test_url, test_dir)
    print(f"\n✓✓ SUCCESS: {result}")
    
    # Verify file exists
    if os.path.exists(result):
        file_size = os.path.getsize(result)
        print(f"✓ File size: {file_size / (1024*1024):.2f} MB")
    
except Exception as e:
    print(f"\n✗ FAILED: {e}")
