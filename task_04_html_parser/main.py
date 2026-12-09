import re
from collections import Counter
from typing import Dict, List


def extract_tags(html: str) -> List[str]:
    return re.findall(r'<[^>]+>', html)


def count_p_tags(html: str) -> int:
    """підраховує кількість тегів"""
    return len(re.findall(r'<p>.*?</p>', html))

def extract_headers(html: str) -> List[str]:
    """витягує текст заголовків"""
    return re.findall(r'<h[12]>(.*?)</h[12]>', html)


def extract_urls(html: str) -> List[str]:
    """витягує всі URL"""
    return re.findall(r'href="(.*?)"', html)


def replace_link_text(html: str, replacement: str = 'LINK') -> str:
    return re.sub(r'(<a[^>]*>).*?(</a>)', rf'\1{replacement}\2', html)


def tag_statistics(html: str) -> Dict[str, int]:
    """обчислює статистику за типами тегів"""
    tag_names = re.findall(r'</?([a-zA-Z0-9]+)', html)
    return dict(Counter(tag_names))


if __name__ == '__main__':
    html = """
    <html>
        <body>
            <h1>Python Development</h1>
            <p>Learn Python programming.</p>
            <h2>Regular Expressions</h2>
            <p>Find and replace text.</p>
            <a href="https://python.org">Python</a>
            <a href="https://docs.python.org">Documentation</a>
        </body>
    </html>
    """

    print(f"всі теги {extract_tags(html)}")
    print(f"кількість тегів {count_p_tags(html)}")
    print(f"заголовки {extract_headers(html)}")
    print(f"URL адреси {extract_urls(html)}")
    print(f"змінений HTML {replace_link_text(html)}")
    print(f"статистика тегів {tag_statistics(html)}")