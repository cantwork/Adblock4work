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

GitHub Actions 每 5 分钟拉取上游原生插件；只有生成文件变化时才提交。也可在 Actions 页面手动运行。

## Attribution

本项目基于 Adblock4limbo 派生。请遵守上游项目的许可与署名要求。
