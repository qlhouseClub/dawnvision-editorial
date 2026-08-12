# DawnVision Editorial

[![Validate theme](https://github.com/qlhouseClub/dawnvision-editorial/actions/workflows/validate.yml/badge.svg)](https://github.com/qlhouseClub/dawnvision-editorial/actions/workflows/validate.yml)

DawnVision Editorial 是一个独立、可移植的编辑型视觉主题。它以高饱和蓝色场域、白纸阅读表面、衬线主导的排版层级、方正结构和克制的功能控件建立识别度。

它不是通用蓝色皮肤，也不是 DawnVision 官网的页面模板。项目保留可转译的视觉机制，不复制原站品牌内容、页面顺序或线上实现漂移。

> **Preview：** 当前版本来自个人工作实践，已经足够支持作者自己的主题接入与验证，但尚未达到稳定公共产品的成熟度。接口、Token、文档结构和兼容范围可能在后续版本中调整；请先在非关键项目中试用，不建议直接作为生产级设计系统依赖。

## 项目状态

- 主题版本：`0.1.0-preview.1`
- 发布通道：Preview / 前瞻版本
- 授权方式：MIT
- 主题权威：可选、参考推导；只有用户明确选择或完成适配裁决后才启用
- 适用方向：编辑出版、研究内容、报告、文化与分析型产品
- 不适合直接套用：高密度运营后台、状态型仪表盘、无法拥有高饱和蓝色场域的品牌

## 目录

```text
DawnVision Editorial/
├── src/
│   ├── tokens.css       # CSS Design Tokens
│   ├── tokens.json      # Agent 与工具可读 Token
│   └── theme.css        # 可复用主题组件语法
├── docs/
│   ├── THEME.zh-CN.md   # 中文完整设计语言与使用方法
│   └── THEME.md         # English design language and validation record
├── preview/
│   └── index.html       # 签名场景与普通状态证明
├── scripts/
│   └── validate.py      # 零第三方依赖的结构校验
├── theme.json           # 项目清单与入口
└── .github/             # GitHub 协作和持续验证
```

## 获取项目

Windows PowerShell、macOS、Linux 均可使用：

```bash
git clone https://github.com/qlhouseClub/dawnvision-editorial.git
cd dawnvision-editorial
```

## 在网页中使用

`theme.css` 会相对导入 `tokens.css`，因此两个文件应保持在同一目录。

```html
<link rel="stylesheet" href="/themes/dawnvision-editorial/theme.css">
<body class="dve-theme">
  <!-- 项目内容 -->
</body>
```

不要在已有设计系统中直接复制 Token。应先把主题语义角色映射到项目批准的 Token；无法表达的机制作为局部扩展提案，得到授权后再进入共享规范。

## 查看预览

在仓库根目录运行：

```bash
python -m http.server 8000
```

然后访问 `http://127.0.0.1:8000/preview/`。

预览通过 Google Fonts 加载 Source Serif 4、Noto Serif SC 和 Noto Sans SC；网络不可用时会使用内置回退字体栈。仓库不捆绑字体文件。

## 交给 Agent 使用

按以下权威顺序提供资料：

1. 当前项目已批准的设计系统、品牌规范与 Design Token
2. 用户对当前项目的明确决定
3. 本仓库的 `theme.json` 与 `docs/THEME.zh-CN.md`；英文工作流可使用 `docs/THEME.md`
4. `src/tokens.json`、`src/tokens.css` 和 `src/theme.css`
5. `preview/index.html`，仅作为机制证明，不作为页面模板

推荐指令：

```text
使用外部主题 DawnVision Editorial 0.1.0-preview.1。先读取 theme.json 与 docs/THEME.zh-CN.md，
确认主题适配性和权威层级，再将语义角色映射到项目已有 Token。
保留场域/白纸关系、编辑尺度跳变、共享内轴和方正规则；
不要复制预览页结构、品牌内容或建立未经授权的第二套设计系统。
同时证明一个签名场景和一个普通功能状态，并检查桌面、移动端与组件内部安全区。
```

## 主题关键约束

- 禁止自动启用；类别相似不代表适配成立。
- 主题不得覆盖已有设计规范或未经授权修改共享 Token。
- 功能控件必须完成普通、悬停、聚焦、禁用和已选状态设计。
- Select 默认值、占位内容、SVG 和焦点均须处于组件内部安全区。
- 默认禁止 Emoji 装饰；图标使用统一 SVG 语法。
- 必须验证签名场景与普通状态，而不是只验证 Hero。
- 移动端需要重新编排，不得机械堆叠桌面布局。

完整中文设计语言、接入方式、Agent 指令与验收方法见 [docs/THEME.zh-CN.md](docs/THEME.zh-CN.md)。英文版见 [docs/THEME.md](docs/THEME.md)。

## 校验

```bash
python scripts/validate.py
```

该命令会检查版本一致性、入口文件、JSON、CSS 引用、预览锚点、内联样式和不应公开的本地路径。GitHub Actions 会在提交和拉取请求中自动运行相同校验。

## 来源与非关联声明

本项目从公开可见的 DawnVision 视觉语言中提炼可转译机制，并对不安全或不稳定的线上实现进行了剔除。它不包含原站 Logo、文章、图像、指标或专有字体文件，也不主张与 DawnVision 网站或其权利人存在官方关联。

第三方字体与参考来源说明见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。

## 贡献与安全

- 贡献流程：[CONTRIBUTING.md](CONTRIBUTING.md)
- 行为准则：[CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)
- 安全报告：[SECURITY.md](SECURITY.md)
- 版本记录：[CHANGELOG.md](CHANGELOG.md)

## License

本项目代码与原创文档采用 [MIT License](LICENSE)。第三方名称、网站内容和字体分别受其自身权利与许可证约束。
