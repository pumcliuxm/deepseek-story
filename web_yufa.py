import streamlit as st
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# --- 1. 页面设置 ---
st.set_page_config(page_title="DeepSeek 故事生成器", page_icon="🤖")
st.title("🤖 DeepSeek AI 故事生成器")

# --- 2. 侧边栏配置 (可选，让界面更专业) ---
with st.sidebar:
    st.markdown("### 配置")
    # 这里为了方便演示直接写死，实际项目中建议用 st.secrets 或环境变量
    api_key = st.text_input("请输入 DeepSeek API Key", type="password", value="")
    st.info("这个 Key 仅在本地运行，不会上传。")


# --- 3. 定义大模型逻辑 (加缓存，避免每次刷新都重连) ---
def get_chain(api_key):
    llm = ChatOpenAI(
        model="deepseek-chat",
        openai_api_key=api_key,
        openai_api_base="https://api.deepseek.com",  # 必填
        temperature=0.7
    )
    prompt = ChatPromptTemplate.from_template("请给我写一个关于 {topic} 的简短故事，风格要{style}一点。")
    output_parser = StrOutputParser()
    chain = prompt | llm | output_parser
    return chain


# --- 4. 界面交互 ---
# 用户输入框
topic = st.text_input("你想听关于什么的故事？", "勇敢的骑士")
style = st.selectbox("选择一种风格", ["幽默", "悬疑", "悲伤", "科幻"])

# 按钮
if st.button("开始生成"):
    if not api_key.startswith("sk-"):
        st.error("请输入正确的 API Key！")
    else:
        # 显示加载转圈圈
        with st.spinner('AI 正在疯狂打字中...'):
            try:
                # 获取链并运行
                chain = get_chain(api_key)
                result = chain.invoke({"topic": topic, "style": style})

                # 展示结果
                st.success("生成完成！")
                st.markdown("### 📜 故事内容")
                st.write(result)
            except Exception as e:
                st.error(f"出错了: {e}")