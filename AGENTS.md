# AGENTS.md

## 项目概述

基于 AlphaTab 的吉他六线谱跟练静态站，包含 13 首可交互 GP7 曲目、75 首元子教学索引与 65 首公开原版谱例。

## 技术栈

- 原生 HTML / CSS / JavaScript，无前端框架或后端接口。
- 本地 `@coderline/alphatab` 1.9.0、Bravura 字体与 SoundFont。

## 注意事项

- 播放器、游标和当前音符高亮必须使用 AlphaTab 原生能力，不手写计时器或游标 DOM。
- 默认仅展示六线谱（`StaveProfile.Tab`），保留“五线谱”切换复选框。

## 静态打包

- 运行 `python3 scripts/build_site.py` 生成静态发布目录 `dist/`。
- 发布副本仅包含运行资源、13 首 `.gp` / `.atex` 与曲库实际引用的 352 张谱页。
- JPG 发布副本通过 macOS `sips` 转为 AVIF（质量 60，最大宽度 1200，不放大小图）；GIF 保持原样，本地原始谱页不修改。
