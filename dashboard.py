import streamlit as st
import pandas as pd
import requests
import time
import random
from collections import Counter

st.set_page_config(page_title="新浪新闻看板", layout="wide")


@st.cache_data(ttl=300)  # 缓存 5 分钟，避免每次刷新都重新爬
def fetch_sina_news(page=1, num=20, lid=2515):
    url = (
        f"https://feed.mix.sina.com.cn/api/roll/get"
        f"?pageid=153&lid={lid}&k=&num={num}&page={page}"
    )
    headers = {"User-Agent": "Mozilla/5.0"}
    resp = requests.get(url, headers=headers, timeout=10)
    resp.raise_for_status()
    items = resp.json().get("result", {}).get("data", [])
    return [
        {
            "title": item.get("title", ""),
            "link": item.get("url", ""),
            "media": item.get("media_name", ""),
            "time": item.get("ctime", ""),
        }
        for item in items
    ]


def fetch_multi_pages(pages=5, num=20, lid=2515):
    all_news, seen = [], set()
    for page in range(1, pages + 1):
        for item in fetch_sina_news(page=page, num=num, lid=lid):
            if item["link"] and item["link"] not in seen:
                seen.add(item["link"])
                all_news.append(item)
        time.sleep(random.uniform(0.5, 1))
    return all_news


# ---------- 页面 ----------
st.title("📰 新浪滚动新闻看板")

pages = st.sidebar.slider("抓取页数", 1, 10, 5)
num = st.sidebar.slider("每页条数", 10, 50, 20)

with st.spinner("正在抓取新闻..."):
    news = fetch_multi_pages(pages=pages, num=num)

if not news:
    st.warning("未抓到数据，请稍后重试")
    st.stop()

df = pd.DataFrame(news)
# 时间戳转可读时间（新浪 ctime 是秒级时间戳）
df["time"] = pd.to_datetime(df["time"], unit="s", errors="coerce")
df = df.sort_values("time", ascending=False)

# 指标卡
col1, col2, col3 = st.columns(3)
col1.metric("新闻总数", len(df))
col2.metric("来源媒体数", df["media"].nunique())
col3.metric(
    "最新发布时间",
    df["time"].max().strftime("%m-%d %H:%M") if df["time"].notna().any() else "-",
)

# 媒体分布柱状图
st.subheader("🏢 来源媒体分布 Top 10")
media_counts = df["media"].value_counts().head(10)
st.bar_chart(media_counts)

# 标题词频
st.subheader("🔤 标题高频词 Top 15")
all_text = "".join(df["title"].tolist())
words = [w for w in all_text if len(w) > 1]  # 简单过滤，更严谨可用 jieba
word_counts = Counter(words).most_common(15)
if word_counts:
    w_df = pd.DataFrame(word_counts, columns=["word", "count"]).set_index("word")
    st.bar_chart(w_df)

# 新闻列表
st.subheader("📋 新闻列表")
st.dataframe(
    df[["title", "media", "time", "link"]],
    use_container_width=True,
    hide_index=True,
    column_config={
        "link": st.column_config.LinkColumn("链接"),
        "time": st.column_config.DatetimeColumn("发布时间", format="MM-DD HH:mm"),
    },
)
