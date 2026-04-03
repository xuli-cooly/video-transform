import whisper
from whisper.utils import get_writer
import os

def generate_subtitles(audio_path, output_dir):
    """
    使用 Whisper 生成字幕并识别语言
    """
    # 加载模型 (small 模型比 base 更准确，且显存占用依然较低)
    model = whisper.load_model("small")
    
    print("正在加载音频并识别语言...")
    audio = whisper.load_audio(audio_path)
    audio = whisper.pad_or_trim(audio)
    mel = whisper.log_mel_spectrogram(audio).to(model.device)
    _, probs = model.detect_language(mel)
    detected_lang = max(probs, key=probs.get)
    print(f"检测到语言: {detected_lang}")

    # 转录音频，强制使用检测到的语言，避免其自动翻译成英文
    print(f"正在以 {detected_lang} 模式进行语音转录...")
    result = model.transcribe(audio_path, language=detected_lang, verbose=False)
    
    # 保存为 SRT 格式
    writer = get_writer("srt", output_dir)
    writer(result, audio_path)
    
    # Whisper 默认生成的路径是 audio_path.srt
    srt_path = os.path.join(output_dir, os.path.basename(audio_path).replace(".wav", ".srt"))
    
    return srt_path, detected_lang

