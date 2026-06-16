#!/usr/bin/env python3
"""
抓取微信公众号文章内容
用法: python3 fetch_article.py <URL>
输出: articles/<文章ID>/article.json
"""

import sys
import json
import os
import re
import requests
from bs4 import BeautifulSoup

def fetch_article(url: str) -> dict:
    headers = {
        "User-Agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 16_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 MicroMessenger/8.0.38"
    }
    resp = requests.get(url, headers=headers, timeout=15)
    resp.encoding = "utf-8"
    soup = BeautifulSoup(resp.text, "html.parser")

    # 标题
    title = soup.find("h1", class_="rich_media_title")
    title = title.get_text(strip=True) if title else "未知标题"

    # 正文
    content_div = soup.find("div", class_="rich_media_content")
    paragraphs = []
    images = []
    if content_div:
        for p in content_div.find_all(["p", "section"]):
            text = p.get_text(strip=True)
            if text:
                paragraphs.append(text)
        for img in content_div.find_all("img"):
            src = img.get("data-src") or img.get("src")
            if src and "mmbiz" in src:
                images.append(src)

    article_id = re.search(r"/s/([^/?]+)", url)
    article_id = article_id.group(1) if article_id else "unknown"

    out = {
        "id": article_id,
        "url": url,
        "title": title,
        "paragraphs": paragraphs[:20],  # 只取前20段
        "images": images[:10],           # 最多10张图
    }

    out_dir = f"articles/{article_id}"
    os.makedirs(out_dir, exist_ok=True)
    with open(f"{out_dir}/article.json", "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)

    print(f"✅ 文章已保存: {out_dir}/article.json")
    print(f"   标题: {title}")
    print(f"   段落数: {len(paragraphs)}")
    print(f"   图片数: {len(images)}")
    return out

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法: python3 fetch_article.py <公众号文章URL>")
        sys.exit(1)
    fetch_article(sys.argv[1])
