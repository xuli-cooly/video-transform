import pysrt
from deep_translator import GoogleTranslator
import time

def translate_srt(input_srt_path, output_srt_path, source_lang='auto', target_lang='zh-CN'):
    """
    翻译 SRT 字幕文件
    """
    # 显式指定编码读取
    try:
        subs = pysrt.open(input_srt_path, encoding='utf-8')
    except:
        subs = pysrt.open(input_srt_path)
        
    translator = GoogleTranslator(source=source_lang, target=target_lang)
    
    print(f"正在将字幕从 {source_lang} 翻译到 {target_lang}...")
    
    for sub in subs:
        if sub.text.strip():
            # 清理文本中的换行符，有助于翻译引擎识别
            original_text = sub.text.replace('\n', ' ')
            try:
                translated_text = translator.translate(original_text)
                if translated_text:
                    sub.text = translated_text
                # 适当限制请求频率
                time.sleep(0.2)
            except Exception as e:
                print(f"翻译行 '{original_text}' 时出错: {e}")
                continue
    
    subs.save(output_srt_path, encoding='utf-8')
    return output_srt_path

