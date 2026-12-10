#!/usr/bin/env python3
"""Build a native Loon .plugin from the upstream Adblock4limbo plugin."""
# One-time push trigger added to validate the first GitHub Actions run.
from __future__ import annotations
import argparse
import re
from pathlib import Path

SEARCH_TAGS = {
    "知道搜索广告(zhidao.baidu.com)",
    "搜索首页广告(www.baidu.com)",
    "搜索结果广告(www.baidu.com)",
    "内容农场(www.bing.com)",
    "内容农场(www.google.com|com.hk)",
}
SEARCH_HOSTS = {
    "www.google.com", "www.google.com.hk",
    "cn.bing.com", "www.bing.com",
    "www.baidu.com", "m.baidu.com", "zhidao.baidu.com",
}

def build(source: str) -> str:
    output = []
    section = ""
    for line in source.splitlines():
        stripped = line.strip()
        if re.fullmatch(r"\[[^]]+\]", stripped):
            section = stripped
        if line.startswith("#!name="):
            output.append("#!name=Adblock4work")
            continue
        if line.startswith("#!desc="):
            output.append(
                "#!desc=基于 Adblock4limbo 的 Loon 原生插件；保留视频、音频、漫画、小说及阅读网站规则，"
                "不启用百度、Bing、Google 搜索过滤。"
            )
            continue
        if section == "[Script]" and "tag=" in line:
            tag = line.rsplit("tag=", 1)[1].strip()
            if tag in SEARCH_TAGS:
                continue
        if section == "[MITM]" and line.startswith("hostname ="):
            prefix, value = line.split("=", 1)
            hosts = [item.strip() for item in value.split(",") if item.strip()]
            hosts = [host for host in hosts if host not in SEARCH_HOSTS]
            output.append(prefix + "= " + ", ".join(hosts))
            continue
        output.append(line)
    return "\n".join(output).rstrip() + "\n"

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(build(args.source.read_text(encoding="utf-8-sig")), encoding="utf-8")

if __name__ == "__main__":
    main()
