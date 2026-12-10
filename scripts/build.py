#!/usr/bin/env python3
"""Build the Adblock4work Loon module from the upstream Adblock4limbo module."""
from __future__ import annotations

import argparse
import re
from pathlib import Path

SEARCH_SCRIPT_LABELS = {
    "知道搜索广告(zhidao.baidu.com)",
    "搜索首页广告(www.baidu.com)",
    "搜索结果广告(www.baidu.com)",
    "内容农场(www.bing.com)",
    "内容农场(www.google.com|com.hk)",
}
SEARCH_MITM_HOSTS = {
    "www.google.com",
    "www.google.com.hk",
    "cn.bing.com",
    "www.bing.com",
    "www.baidu.com",
    "m.baidu.com",
    "zhidao.baidu.com",
}


def build(source: str) -> str:
    result: list[str] = []
    section = ""
    for line in source.splitlines():
        stripped = line.strip()
        if re.fullmatch(r"\[[^]]+\]", stripped):
            section = stripped

        if line.startswith("#!name="):
            result.append("#!name=Adblock4work")
            continue
        if line.startswith("#!desc="):
            result.append(
                "#!desc=基于 Adblock4limbo，保留视频、音频、漫画、小说及阅读网站过滤；"
                "不启用百度、Bing、Google 搜索结果过滤。上游 JS 保持原引用并自动更新。"
            )
            continue

        if section == "[Script]":
            label = line.split(" =", 1)[0] if " =" in line else ""
            if label in SEARCH_SCRIPT_LABELS:
                continue

        if section == "[MITM]" and line.startswith("hostname ="):
            match = re.match(r"^(hostname\\s*=\\s*%APPEND%\\s*)(.*)$", line)
            if match:
                hosts = [item.strip() for item in match.group(2).split(",") if item.strip()]
                hosts = [host for host in hosts if host not in SEARCH_MITM_HOSTS]
                result.append(match.group(1) + ", ".join(hosts))
                continue

        # Remove obsolete, commented-out search-engine redirect examples only.
        if re.match(r"^#\\s*(www\\.google\\.com 跳转|百度网页跳转至手机网页版本)", line):
            continue
        if re.match(r"^#\\s*\\(\\^https\\?:.*www\\.google\\.com", line):
            continue
        if re.match(r"^#\\s*\\^https\\?:.*www\\.baidu\\.com", line):
            continue

        result.append(line)

    return re.sub(r"\\n{4,}", "\\n\\n\\n", "\\n".join(result)) + "\\n"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(build(args.source.read_text(encoding="utf-8")), encoding="utf-8")


if __name__ == "__main__":
    main()
