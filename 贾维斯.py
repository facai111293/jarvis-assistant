import speech_recognition as sr
import os
import time
import subprocess
import asyncio
import pygame
import re
import socket
import threading

# --- 1. 声音播放器 ---
def speak(text):
    if not text: return
    print(f"🤖 贾维斯回复: {text}")
    clean_text = re.sub(r'[^\w\s\u4e00-\u9fa5，。！？、：；,.?!]', '', text)
    if os.path.exists("jarvis_voice.mp3"):
        try: os.remove("jarvis_voice.mp3")
        except: pass

    async def generate_voice():
        cmd = f'edge-tts --voice zh-CN-YunxiNeural --text "{clean_text}" --write-media jarvis_voice.mp3'
        proc = await asyncio.create_subprocess_shell(cmd, stdout=asyncio.subprocess.DEVNULL, stderr=asyncio.subprocess.DEVNULL)
        await proc.communicate()

    asyncio.run(generate_voice())
    
    if os.path.exists("jarvis_voice.mp3") and os.path.getsize("jarvis_voice.mp3") > 0:
        try:
            pygame.mixer.init()
            pygame.mixer.music.load("jarvis_voice.mp3")
            pygame.mixer.music.play()
            while pygame.mixer.music.get_busy(): time.sleep(0.05)
            pygame.mixer.quit()
        except Exception as e:
            print(f"❌ 播放器故障: {e}")

# --- 2. 核心设置 ---
recognizer = sr.Recognizer()
recognizer.energy_threshold = 400 
recognizer.dynamic_energy_threshold = False 
recognizer.pause_threshold = 1.2 

# --- 3. 链路自愈 ---
def is_gateway_alive(port=18789):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        return s.connect_ex(('127.0.0.1', port)) == 0

def chat_with_llm(user_text):
    if not is_gateway_alive():
        print("⚠️ 网关未就绪，正在尝试重连...")
        subprocess.Popen(["openclaw", "gateway"], shell=True)
        time.sleep(5)
    
    print("🧠 贾维斯正在执行...")
    final_reply = ""
    try:
        command = f'openclaw agent --session-id my_local_jarvis --message "{user_text}"'
        result = subprocess.run(command, shell=True, capture_output=True, text=True, encoding='utf-8', timeout=45)
        
        if result.returncode == 0:
            lines = result.stdout.strip().split('\n')
            clean_lines = [line.replace("│ ◇ ", "").replace("│", "").replace("🦞", "").strip() 
                           for line in lines if "OpenClaw" not in line and line.strip()]
            final_reply = " ".join(clean_lines) if clean_lines else "任务执行完毕。"
        else:
            final_reply = "执行出错，网关内部反馈异常。"
            print(f"❌ 报错日志: {result.stderr}")
            
    except subprocess.TimeoutExpired:
        final_reply = "执行超时，正在重启网关。"
        subprocess.run(['taskkill', '/F', '/IM', 'openclaw.exe'], capture_output=True)
        subprocess.Popen(["openclaw", "gateway"], shell=True)
    except Exception as e:
        final_reply = f"系统链路故障: {e}"
        
    return final_reply if final_reply else "任务已处理，但未返回文本。"

# --- 4. 听觉逻辑 ---
def wait_for_wakeup():
    with sr.Microphone() as source:
        try:
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=3)
            text = recognizer.recognize_google(audio, language="zh-CN")
            return "贾维斯" in text
        except: return False

def listen_to_instruction():
    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        print("⚡ [系统已唤醒] 请讲...")
        try:
            print("🎙️ (正在监听...)")
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=30)
            print("⏳ 正在把您的声音转成文字...")
            text = recognizer.recognize_google(audio, language="zh-CN")
            print(f"👤 陛下: {text}")
            return text
        except sr.UnknownValueError:
            speak("抱歉，我没听清，陛下能否再重复一次？")
            return ""
        except sr.RequestError:
            speak("网络连接出现异常，无法识别您的声音。")
            return ""
        except Exception as e:
            print(f"❌ 监听时发生错误: {e}")
            return ""

# --- 5. 主循环 ---
if __name__ == "__main__":
    print("=== 贾维斯高级语音系统已就位 ===")
    speak("陛下，系统已就绪。")
    
    while True:
        if wait_for_wakeup():
            speak("我在。")
            user_text = listen_to_instruction()
            
            if user_text and len(user_text) > 2:
                if "退出" in user_text:
                    speak("系统已挂起。")
                    break
                ai_reply = chat_with_llm(user_text)
                speak(ai_reply)
            
            time.sleep(0.5)