import requests
import time
import random
import csv


def fetch_sina_news(page=1, num=20, lid=2515):
    url = (
        f"https://feed.mix.sina.com.cn/api/roll/get"
        f"?pageid=153&lid={lid}&k=&num={num}&page={page}"
    )
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/120.0.0.0 Safari/537.36"
        )
    }
    resp = requests.get(url, headers=headers, timeout=10)
    resp.raise_for_status()
    data = resp.json()
    items = data.get("result", {}).get("data", [])
    return [
        {"title": item.get("title", ""), "link": item.get("url", "")} for item in items
    ]


def fetch_multi_pages(pages=3, num=20, lid=2515):
    all_news = []
    seen = set()
    for page in range(1, pages + 1):
        print(f"正在抓取第 {page} 页...")
        try:
            news = fetch_sina_news(page=page, num=num, lid=lid)
        except requests.RequestException as e:
            print(f"第 {page} 页抓取失败: {e}")
            continue

        new_count = 0
        for item in news:
            link = item["link"]
            # 用链接作为唯一标识去重
            if link and link not in seen:
                seen.add(link)
                all_news.append(item)
                new_count += 1

        print(f"  本页 {len(news)} 条，新增 {new_count} 条")
        time.sleep(random.uniform(1, 2))  # 礼貌延迟，避免请求过快

    return all_news


if __name__ == "__main__":
    print("开始抓取新浪新闻...")
    news = fetch_multi_pages(pages=5, num=20)  # 抓 5 页，每页 20 条
    print(f"\n去重后共获取 {len(news)} 条新闻\n")
    for item in news[:15]:
        print(item["title"], "|", item["link"])
    with open("sina_news.csv", "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=["title", "link"])
        writer.writeheader()
        writer.writerows(news)
    print("已保存到 sina_news.csv")
