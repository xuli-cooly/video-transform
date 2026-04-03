import os
import sys
from audio_processor import extract_audio
from subtitle_gen import generate_subtitles
from translator import translate_srt
from video_merger import merge_subtitles

def main():
    # 路径配置
    video_input = "video-tranform/datas/source.mp4"
    temp_dir = "video-tranform/temp"
    output_dir = "video-tranform/datas"
    
    if not os.path.exists(video_input):
        print(f"找不到输入视频: {video_input}")
        return

    if not os.path.exists(temp_dir):
        os.makedirs(temp_dir)

    # 1. 提取音频
    audio_path = os.path.join(temp_dir, "temp_audio.wav")
    print("步骤 1: 提取音频...")
    if not extract_audio(video_input, audio_path):
        print("提取音频失败")
        return

    # 2. 生成原始字幕并识别语言
    print("步骤 2: 语音识别与字幕生成...")
    original_srt, lang = generate_subtitles(audio_path, temp_dir)
    print(f"识别语言为: {lang}, 原始字幕保存至: {original_srt}")

    # 3. 翻译字幕
    translated_srt = os.path.join(temp_dir, "translated_zh.srt")
    print("步骤 3: 翻译字幕...")
    translate_srt(original_srt, translated_srt, source_lang=lang, target_lang='zh-CN')
    print(f"中文字幕已生成: {translated_srt}")

    # 4. 合成视频
    output_video = os.path.join(output_dir, "final_video_cn.mp4")
    print("步骤 4: 合成视频...")
    if merge_subtitles(video_input, translated_srt, output_video):
        print(f"任务完成！最终视频保存至: {output_video}")
    else:
        print("视频合成失败")

if __name__ == "__main__":
    main()

