#!/usr/bin/env python3
"""Convert Adblock4limbo's Surge module into a native Loon plugin."""
# Temporary rebuild trigger after fixing the concurrent push race.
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
SCRIPT_RE = re.compile(
    r'^\s*(.*?)\s*=\s*type=http-response\s*,\s*pattern="(.*)"'
    r'\s*,\s*requires-body=(\d+)\s*,\s*max-size=[^,]*'
    r'\s*,\s*script-path=([^,]+)\s*,\s*script-update-interval=[^,]+\s*$'
)


def convert(source: str) -> str:
    output: list[str] = []
    section = ""
    seen_rewrite = False

    for line in source.lstrip("\ufeff").splitlines():
        stripped = line.strip()
        if re.fullmatch(r"\[[^]]+\]", stripped):
            section = stripped
            if section in {"[URL Rewrite]", "[Header Rewrite]"}:
                if not seen_rewrite:
                    output.append("[Rewrite]")
                    seen_rewrite = True
                continue
            output.append(section)
            continue

        if line.startswith("#!name="):
            output.append("#!name=Adblock4work")
            continue
        if line.startswith("#!desc="):
            output.append(
                "#!desc=基于 Adblock4limbo GitHub 上游构建的 Loon 原生插件；"
                "保留视频、音频、漫画、小说及阅读规则，不启用百度、Bing、Google 搜索过滤。"
            )
            continue

        if section in {"[URL Rewrite]", "[Header Rewrite]"}:
            output.append(line)
            continue

        if section == "[Script]" and stripped and not stripped.startswith("#"):
            match = SCRIPT_RE.match(line)
            if not match:
                raise ValueError(f"Unsupported upstream Script rule; refusing lossy conversion: {line}")
            tag, pattern, requires_body, script_path = match.groups()
            tag = tag.strip()
            if tag in SEARCH_TAGS:
                continue
            requires = "true" if requires_body == "1" else "false"
            output.append(
                f"http-response {pattern} script-path={script_path.strip()}, "
                f"requires-body={requires}, tag={tag}"
            )
            continue

        if section == "[MITM]" and line.startswith("hostname ="):
            prefix, value = line.split("=", 1)
            hosts = [host.strip() for host in value.split(",") if host.strip()]
            hosts = [host for host in hosts if host not in SEARCH_HOSTS]
            output.append(prefix + "= " + ", ".join(hosts))
            continue

        output.append(line)

    result = re.sub(r"\n{3,}", "\n\n", "\n".join(output)).strip() + "\n"
    if "[Rewrite]" not in result or "[Script]" not in result or "[MITM]" not in result:
        raise ValueError("Converted output is missing a required Loon section")
    if any(tag in result for tag in SEARCH_TAGS):
        raise ValueError("A search-engine script tag remains in converted output")
    if "imasdk.googleapis.com" not in result:
        raise ValueError("Expected video-ad MITM hostname is missing")
    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(convert(args.source.read_text(encoding="utf-8-sig")), encoding="utf-8")


if __name__ == "__main__":
    main()
