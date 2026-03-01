#!/usr/bin/env python3
import argparse
import datetime as dt
import os
import re
import time
from pathlib import Path

DEFAULT_REPO = Path('/home/chen/terminal-notes')
DEFAULT_CATEGORIES = ['对话总结']
DEFAULT_TAGS = ['openclaw', 'hugo']
COLUMN_PRESETS = {
    '对话随记': {
        'categories': ['对话随记'],
        'tags': ['openclaw', 'hugo', 'notes'],
    },
    '技术排障': {
        'categories': ['技术排障'],
        'tags': ['openclaw', 'hugo', 'debug'],
    },
    '灵感碎片': {
        'categories': ['灵感碎片'],
        'tags': ['openclaw', 'hugo', 'ideas'],
    },
}


def kebab(s: str) -> str:
    s = s.strip().lower()
    s = re.sub(r'[^a-z0-9\u4e00-\u9fff\s-]', '', s)
    s = re.sub(r'\s+', '-', s)
    s = re.sub(r'-+', '-', s).strip('-')
    if not s:
        return ''
    # 仅保留 ascii 作为 slug；中文标题回退时间戳
    if re.search(r'[\u4e00-\u9fff]', s):
        return ''
    return s


def parse_csv(v: str | None, default: list[str]) -> list[str]:
    if not v:
        return default
    out = [x.strip() for x in v.split(',') if x.strip()]
    return out or default


def parse_single_category(v: str | None, default: list[str]) -> list[str]:
    vals = parse_csv(v, default)
    # 只保留一个分类（第一个）
    return [vals[0]] if vals else [default[0]]


def yaml_list(items: list[str]) -> str:
    escaped = [x.replace('"', '\\"') for x in items]
    return '[' + ', '.join(f'"{x}"' for x in escaped) + ']'


def main() -> int:
    p = argparse.ArgumentParser(description='Create a Hugo post from summary text')
    p.add_argument('--repo', default=str(DEFAULT_REPO), help='Hugo repo root')
    p.add_argument('--title', default='对话总结')
    p.add_argument('--body', help='Body text directly')
    p.add_argument('--body-file', help='Read body from file path')
    p.add_argument('--column', choices=list(COLUMN_PRESETS.keys()), help='Fixed column preset')
    p.add_argument('--categories', help='Comma separated categories')
    p.add_argument('--tags', help='Comma separated tags')
    p.add_argument('--slug', help='Custom slug')
    args = p.parse_args()

    repo = Path(args.repo).expanduser().resolve()
    posts_dir = repo / 'content' / 'posts'
    posts_dir.mkdir(parents=True, exist_ok=True)

    if args.body_file:
        body = Path(args.body_file).expanduser().read_text(encoding='utf-8').strip()
    else:
        body = (args.body or '').strip()

    if not body:
        raise SystemExit('body is empty; provide --body or --body-file')

    now = dt.datetime.now().astimezone()
    today = now.date().isoformat()
    date_value = now.strftime('%Y-%m-%dT%H:%M:00%z')
    date_value = date_value[:-2] + ':' + date_value[-2:]
    slug = (args.slug or '').strip() or kebab(args.title)
    if not slug:
        slug = f'post-{int(time.time())}'

    preset = COLUMN_PRESETS.get(args.column or '', {})
    default_categories = preset.get('categories', DEFAULT_CATEGORIES)
    default_tags = preset.get('tags', DEFAULT_TAGS)

    categories = parse_single_category(args.categories, default_categories)
    tags = parse_csv(args.tags, default_tags)

    filename = f'{today}-{slug}.md'
    path = posts_dir / filename

    content = (
        '---\n'
        f'title: "{args.title.replace("\"", "\\\"")}"\n'
        f'date: {date_value}\n'
        f'categories: {yaml_list(categories)}\n'
        f'tags: {yaml_list(tags)}\n'
        '---\n\n'
        f'{body}\n'
    )

    path.write_text(content, encoding='utf-8')

    print(str(path))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
