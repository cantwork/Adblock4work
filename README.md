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

- 按 GitHub Actions 默认时区 UTC，每小时第 47 分钟自动同步一次。
- 修改 Workflow 或 `scripts/` 下的构建脚本时，也会自动触发一次构建，便于及时发现自动化配置问题。
- 也可以在 GitHub Actions 页面手动触发 `Build native Loon plugin`。
- 每次运行从上游 GitHub 仓库获取最新的 `Adblock4limbo.sgmodule`，转换并校验 Loon 插件。
- 仅当生成的 `Adblock4work.plugin` 内容发生变化时，才提交更新。

转换脚本遇到未知 Script 格式会直接失败，避免静默丢失规则。

## Attribution

本项目基于 Adblock4limbo 派生，请遵守上游项目的许可与署名要求。
