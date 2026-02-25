import re

import requests
from bs4 import BeautifulSoup


def search(query):
    url = f"https://www.baidu.com/s?wd={query.replace(' ', '+')}"
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.3',
        'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
        'Referer': 'https://www.baidu.com/',
        'Connection': 'keep-alive'
    }
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()  # 检查请求是否成功
        soup = BeautifulSoup(response.text, 'html.parser')

        # 使用更通用的选择器
        results = []
        for result in soup.find_all('div', class_=re.compile(r'c-abstract|c-span-last')):
            results.append(result.get_text().strip())

        # 如果仍然没有结果，尝试其他通用选择器
        if not results:
            for result in soup.find_all('div', class_=re.compile(r'op-bk-pg|op-bk-pg-content')):
                results.append(result.get_text().strip())

        # 添加调试信息
        if not results:
            print("未找到任何搜索结果")

        return '\n'.join(results)
    except requests.RequestException as e:
        print(f"请求错误: {e}")
        return "请求错误"
    except Exception as e:
        print(f"处理错误: {e}")
        return "处理错误"