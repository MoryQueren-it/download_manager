import yt_dlp
import os
import traceback

# Try to use ffmpeg from imageio-ffmpeg if available
try:
    import imageio_ffmpeg
    FFMPEG_PATH = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG_PATH = None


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

        # First attempt: try with best video + audio combination
        ydl_opts = {
            'outtmpl': os.path.join(output_dir, '%(title)s.%(ext)s'),
            'format': 'bestvideo+bestaudio/best',
            'merge_output_format': 'mp4',
            'noplaylist': True,
            'progress_hooks': [hook],
            'quiet': False,
            'no_warnings': False,
        }
        
        # Add ffmpeg path if available
        if FFMPEG_PATH:
            ydl_opts['ffmpeg_location'] = FFMPEG_PATH

        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=True)
                final_path = ydl.prepare_filename(info)

                if final_path.endswith(".webm"):
                    final_path = final_path.replace(".webm", ".mp4")

                print("✓ Fichier final :", final_path)
                return final_path

        except yt_dlp.utils.DownloadError as e:
            # If ffmpeg is missing, fallback to single best format
            if 'ffmpeg' in str(e).lower():
                print("\n⚠️ ffmpeg non trouvé. Utilisation du meilleur format unique disponible...")
                
                # Fallback: use best single format (video with audio)
                ydl_opts_fallback = {
                    'outtmpl': os.path.join(output_dir, '%(title)s.%(ext)s'),
                    'format': 'best[ext=mp4]/best[ext=webm]/best',
                    'noplaylist': True,
                    'progress_hooks': [hook],
                    'quiet': False,
                    'no_warnings': False,
                }
                
                try:
                    with yt_dlp.YoutubeDL(ydl_opts_fallback) as ydl:
                        info = ydl.extract_info(url, download=True)
                        final_path = ydl.prepare_filename(info)
                        print("✓ Fichier final :", final_path)
                        return final_path
                except Exception as e2:
                    print(f"✗ Erreur lors du fallback : {str(e2)}")
                    traceback.print_exc()
                    raise e2
            else:
                # Other YouTube-related errors
                print(f"✗ Erreur YouTube : {str(e)}")
                traceback.print_exc()
                raise e

        except Exception as e:
            print(f"✗ Erreur inattendue : {str(e)}")
            traceback.print_exc()
            raise e
