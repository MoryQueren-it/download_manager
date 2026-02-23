import yt_dlp
import os
import traceback


class YouTubeDownloader:

    def download(self, url, output_dir, progress_callback=None):

        if "shorts/" in url:
            video_id = url.split("shorts/")[1].split("?")[0]
            url = f"https://www.youtube.com/watch?v={video_id}"

        os.makedirs(output_dir, exist_ok=True)

        def hook(d):
            if d['status'] == 'downloading':
                total = d.get('total_bytes') or d.get('total_bytes_estimate')
                downloaded = d.get('downloaded_bytes', 0)
                if total:
                    percent = int(downloaded * 100 / total)
                    if progress_callback:
                        progress_callback(percent)

            elif d['status'] == 'finished':
                if progress_callback:
                    progress_callback(100)

        ydl_opts = {
            'outtmpl': os.path.join(output_dir, '%(title)s.%(ext)s'),
            'format': 'bestvideo+bestaudio/best',
            'merge_output_format': 'mp4',
            'noplaylist': True,
            'progress_hooks': [hook],
        }

        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=True)

                final_path = ydl.prepare_filename(info)

                if final_path.endswith(".webm"):
                    final_path = final_path.replace(".webm", ".mp4")

                print("Fichier final :", final_path)

                return final_path

        except Exception as e:
            traceback.print_exc()
            raise e
