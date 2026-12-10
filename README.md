# Adblock4work

基于 [Adblock4limbo](https://github.com/limbopro/Adblock4limbo) 的 Loon 原生插件精简版。

- 上游使用 `https://limbopro.com/Adblock4limbo.plugin`，不是 Surge 的 `.sgmodule`。
- 保留上游所有 Rewrite 和非搜索类 Script 规则，以及原有远程 JS 引用。
- 仅移除百度、Bing、Google 的 5 条搜索过滤脚本和对应 MITM 主机名。
- 其余视频、音频、漫画、小说、阅读等规则保持不变。

## Loon

订阅地址：

`https://raw.githubusercontent.com/cantwork/Adblock4work/main/Adblock4work.plugin`

## 自动同步

自动同步暂时暂停：GitHub Actions Runner 请求上游 `https://limbopro.com/Adblock4limbo.plugin` 时收到 HTTP 404。待上游提供 Runner 可访问的原生插件地址后，再恢复定时同步。当前仓库中的插件由用户提供的原始 `.plugin` 文件生成。

## Attribution

本项目基于 Adblock4limbo 派生。请遵守上游项目的许可与署名要求。
