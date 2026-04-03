import ffmpeg
import os

def merge_subtitles(video_path, srt_path, output_path):
    """
    将字幕烧录进视频
    """
    if os.path.exists(output_path):
        try:
            os.remove(output_path)
        except:
            pass
    
    # 转换为绝对路径，并处理 ffmpeg subtitles 滤镜的路径转义问题
    abs_srt_path = os.path.abspath(srt_path)
    
    # 在 macOS/Linux 下，ffmpeg 的 subtitles 滤镜路径中的冒号需要转义，或者直接使用相对路径
    # 这里我们尝试使用相对路径来减少转义问题
    rel_srt_path = os.path.relpath(srt_path)

    print(f"开始合并字幕: {rel_srt_path} -> {output_path}")
    
    try:
        (
            ffmpeg
            .input(video_path)
            .output(output_path, vf=f"subtitles={rel_srt_path}")
            .overwrite_output()
            .run(capture_stdout=True, capture_stderr=True)
        )
        return output_path
    except ffmpeg.Error as e:
        print(f"合并字幕出错 (FFmpeg Error):")
        print(e.stderr.decode())
        return None

