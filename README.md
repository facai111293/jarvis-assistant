# 贾维斯 - AI语音助手

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue)]()
[![License](https://img.shields.io/badge/license-MIT-green)]()

一个基于语音的AI助手，支持语音唤醒、语音问答、语音播报回复。

## ✨ 功能特点

- 🎙️ **语音唤醒**：喊“贾维斯”即可唤醒
- 🧠 **AI问答**：调用 OpenClaw + 大模型回答问题
- 🔊 **语音播报**：回复内容自动转为语音播放
- 💻 **电脑操控**：可通过语音让 AI 操作电脑（建立文件夹、打开网站等）

## 🎯 使用场景

- 会议中快速获取信息
- 不方便打字时的语音交互
- 通过语音控制电脑操作

## 📦 依赖安装

```bash
pip install speech_recognition pygame edge-tts asyncio
🔧 使用前准备
安装并启动 OpenClaw 网关

确保麦克风正常工作

🚀 运行
bash
python jarvis.py
📋 语音命令示例
你说	贾维斯做
“贾维斯，今天天气怎么样”	查询天气并语音播报
“贾维斯，帮我创建一个文件夹”	在电脑上创建文件夹
“贾维斯，打开百度”	打开百度网站
“贾维斯，退出”	关闭系统
🛠️ 技术架构
text
用户语音 → 麦克风 → 语音识别 → OpenClaw网关 → 大模型 → 回复内容 → TTS语音播报
📁 项目结构
text
jarvis-assistant/
├── jarvis.py          # 主程序
├── README.md          # 项目说明
└── requirements.txt   # 依赖列表（可选）
📝 requirements.txt（可选）
text
speech_recognition
pygame
edge-tts
asyncio
🔄 版本规划
版本	功能	状态
v0.5	基础语音问答	✅
v0.6	腾讯会议收声	✅
v0.7	语音播报回应	✅
v0.8	手机远程控制电脑	✅
v1.0	稳定版	📅 计划中
📞 联系方式
GitHub: facai111293

个人网站: facai111293.github.io