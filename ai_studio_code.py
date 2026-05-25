import streamlit as st
import pandas as pd
import google.generativeai as genai
import requests
from bs4 import BeautifulSoup
import io

# 1. 配置你的 Gemini API KEY (在 AI Studio 中获取)
st.set_page_config(page_title="竞品调研专家", layout="wide")
api_key = st.sidebar.text_input("输入你的 Gemini API Key", type="password")

if api_key:
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-1.5-pro')

    st.title("💻 笔记本竞品调研自动填表工具")
    url = st.text_input("请输入 DNS.ru 产品链接：")

    if st.button("开始自动调研") and url:
        with st.spinner('正在抓取 DNS.ru 数据并分析...'):
            try:
                # 2. 模拟抓取 (由于 DNS.ru 有防护，这里采用获取文本的方式)
                headers = {"User-Agent": "Mozilla/5.0"}
                response = requests.get(url, headers=headers)
                soup = BeautifulSoup(response.text, 'html.parser')
                page_content = soup.get_text()[:10000] # 截取前 1w 字交给 AI

                # 3. 构建 Prompt 调用 Gemini
                prompt = f"""
                从以下网页文本中提取参数，严格对应 22 项：Model Name, Screen Size, Screen Type, CPU, GPU, DDR, Hard Drive, Battery, Adapter, Camera, Sound, WiFi, Bluetooth, HDMI port, Fingerprint, Body Material, Backlit keyboard, Weight, Thickness, Pre-installed OS, Size, RRP。
                文本内容如下：
                {page_content}
                
                请直接返回 Markdown 表格。
                """
                
                ai_response = model.generate_content(prompt)
                
                # 4. 展示结果
                st.markdown("### 调研分析结果")
                st.markdown(ai_response.text)
                
                # 5. 导出功能 (简易版)
                st.info("提示：你可以直接复制上表到 Excel 中。")

            except Exception as e:
                st.error(f"发生错误: {e}")
else:
    st.warning("请在左侧侧边栏输入你的 API Key 以启动网站。")