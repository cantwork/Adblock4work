# Adblock4work

A Loon-focused derivative of [Adblock4limbo](https://github.com/limbopro/Adblock4limbo).

## What is changed

- Keeps the upstream module's remote JavaScript references unchanged.
- Removes only the five search-engine response rules for Baidu, Bing and Google.
- Removes the corresponding search-engine hostnames from the module's MITM list.
- Keeps video, audio, manga, novel, reading-site and other upstream rules intact.
- Does not remove general advertising endpoints used by video players (for example, \`imasdk.googleapis.com\`).

## Loon subscription

\`\`\`text
https://raw.githubusercontent.com/cantwork/Adblock4work/main/Adblock4work.sgmodule
\`\`\`

## Automatic updates

GitHub Actions checks the upstream module every five minutes and commits a rebuilt module only when its content changes. You can also run the workflow manually from the Actions tab.

The build script intentionally filters by exact rule labels and exact MITM hostnames, not by line numbers, so upstream reordering does not break the filter.

## License and attribution

This project is derived from Adblock4limbo. The upstream JavaScript references and upstream license/attribution links are retained. See the upstream [LICENSE](https://github.com/limbopro/Adblock4limbo/blob/main/LICENSE).
