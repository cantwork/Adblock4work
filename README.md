# Adblock4work

基于 [limbopro/Adblock4limbo](https://github.com/limbopro/Adblock4limbo) 的 Loon 原生插件精简版。

## 处理方式

- GitHub Actions 直接读取上游仓库的 `Adblock4limbo.sgmodule`，不请求 limbopro.com。
- 将 Surge 的 `[URL Rewrite]`、`[Header Rewrite]` 转为 Loon 的 `[Rewrite]`。
- 将 Surge `[Script]` 规则转换为 Loon 原生插件脚本语法。
- 保留原有远程 JS 地址，不复制或修改上游 JS。
- 仅移除百度、Bing、Google 的 5 条搜索过滤脚本及对应 MITM 主机名。
- 其余视频、音频、漫画、小说、阅读及其他规则保留。

## Loon subscription

`https://raw.githubusercontent.com/cantwork/Adblock4work/main/Adblock4work.plugin`

## Actions

目前提供手动运行，并临时启用对 `scripts/build.py` 的 push 触发，用于验证转换流程。同步频率暂不设置；验证通过后再按每天一次配置。

转换脚本遇到未知 Script 格式会直接失败，避免静默丢失规则。

## Attribution

本项目基于 Adblock4limbo 派生，请遵守上游项目的许可与署名要求。
