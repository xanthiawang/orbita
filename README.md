# ORBITA

能拆给朋友一起弹的 AI 吉他。这是产品与服务设计课程的概念设计路演稿，做成了一屏一页的网页。

在线看 https://xanthiawang.github.io/orbita/

最后一页的按钮会打开能弹的演示，文件在 `demo` 文件夹里。

## 设计备份

`设计备份` 文件夹里有成品效果图、线稿、三维模型和制作图，说明见 [设计备份/README.md](设计备份/README.md)。它原来是单独的仓库 `orbita-design`，2026 年 12 月 31 日并到这里。

## 重新生成

改 `build/deck.py` 和同一文件夹里的几个数据文件，然后运行 `python3 build/deck.py`。它会重写 `index.html`，并检查缺图和标点。

## 图片和模型

产品图、结构图和场景图由我们生成，是示意图。太空里的乐器照片和同类产品的图片来自各机构和品牌的公开页面，出处列在网页的最后一页，只用于课程汇报。

演示里的 AI 键盘伴奏用的是 Google Magenta 的 magentamusic.js 和它的 chord_pitches_improv 模型。
