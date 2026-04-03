import ffmpeg
import os

def extract_audio(video_path, audio_path):
    """
    从视频中提取音频
    """
    if os.path.exists(audio_path):
        os.remove(audio_path)
    
    try:
        (
            ffmpeg
            .input(video_path)
            .output(audio_path, acodec='pcm_s16le', ac=1, ar='16k')
            .run(quiet=True)
        )
        return audio_path
    except ffmpeg.Error as e:
        print(f"提取音频出错: {e.stderr.decode()}")
        return None

