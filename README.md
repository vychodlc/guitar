# Guitar Tab Practice Studio (`demos/guitar`)

基于官方开源 [`@coderline/alphatab`](https://github.com/CoderLine/alphaTab) 1.9.0 的本地六线谱跟练页面，并收录元子弹吉他的 75 首主教学曲目索引。

## 核心能力

- **原生 AlphaTab 谱面与播放器**：使用官方 TAB 渲染、SoundFont 发声、播放/暂停、当前音符高亮和播放游标；没有自制 SVG 六线谱、手写播放计时器或游标 DOM 补丁。
- **默认纯六线谱**：默认 `StaveProfile.Tab`，可按需勾选“五线谱”切换到 `ScoreTab`。
- **指板被动同步**：顶部指板仅响应 AlphaTab 的 `playedBeatChanged` / `beatMouseDown`，不接管播放进度。
- **75 首元子曲库**：包含官方难度星级、教学/演示/慢速视频入口；65 首带公开原版谱例的曲目可直接浏览本地高清谱页。
- **本地谱图查看器**：支持上一页/下一页、缩放、方向键翻页和 Escape 关闭。
- **Guitar Pro 导出**：每首已转录曲目生成 AlphaTex 和标准 GP7 ZIP 容器的 `.gp`，可导入 Guitar Pro 7/8 及其他兼容软件。

## 启动与验证

```bash
./run.sh build   # 生成单曲配置、.atex、.gp 和前端曲库包
./run.sh test    # 校验小节、GP7/GPIF、75 首索引及本地谱图引用
./run.sh serve   # http://127.0.0.1:8792
```

也可通过静态 HTTP 服务打开 `index.html`。浏览器播放需要加载 `vendor/alphatab/soundfont/sonivox.sf2`。

## 目录结构

```text
config/
  songs/<song-id>.json     # 一曲一文件的声明式音符与指板配置
  yuanzi-repertoire.json  # 75 首曲目、难度、视频与谱例索引
  catalog.js              # 自动生成的前端打包文件，请勿手改
scripts/
  build_data.py           # 汇总单曲配置构建器
  build_gp.js             # AlphaTex -> GP7 -> catalog.js
  fetch_yuanzi.py         # 曲库与公开谱例抓取
scores/
  <song-id>.atex
  <song-id>.gp
assets/scores/<song-key>/ # 公开原版高清谱页
vendor/alphatab/          # 本地 AlphaTab、字体与 SoundFont
```

## 更新元子曲库与谱例

```bash
python3 scripts/fetch_yuanzi.py                 # 全量刷新 75 首索引和公开谱例
python3 scripts/fetch_yuanzi.py --only-missing  # 只补抓没有本地谱页的曲目
python3 scripts/fetch_yuanzi.py --no-download   # 刷新索引并复用本地谱页
node scripts/build_gp.js                       # 同步到前端 catalog.js
```

抓取器优先读取 B 站服务端专栏正文，Headless Chrome 仅作兜底；支持 JPG/PNG/GIF 谱页并排除封面、二维码和分隔图。

## 转录状态说明

`.gp` 可正常打开和播放只证明文件结构有效，不等于音符已经逐小节校对。新增曲目配置中的 `transcriptionStatus` / `transcriptionNotes` 用于记录初始转录、复杂反复未展开、节奏近似或待听感复核等限制；原谱图片和教学视频始终保留作为核对依据。谱例权利归原作者及制谱者所有，本地素材用于个人学习跟练。

## 静态站点打包

```bash
python3 scripts/build_site.py
```

`build_site.py` 会将运行所需的静态资源、13 首 `.gp` / `.atex` 与曲库实际引用的 352 张谱页打包到 `dist/`（不包含开发脚本或抓取缓存），并将 JPG 谱页发布副本转换为 AVIF（质量 60、最大宽度 1200、不放大小图），GIF 保持原样；本地原始谱页不会修改。生成的 `dist/` 可直接托管至任意静态站点服务。
