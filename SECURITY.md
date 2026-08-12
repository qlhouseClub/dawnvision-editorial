# Security Policy

## Supported version

仅维护最新发布版本。

## Reporting

请不要公开提交包含未修复安全问题的 Issue。通过 GitHub 仓库的 Security 页面使用 Private vulnerability reporting；如果该功能尚未启用，请联系仓库维护者并只提供最小必要信息。

报告应包括受影响文件或版本、复现条件、影响、建议修复方式，以及是否涉及外部资源加载或内容注入。

不要在报告、Issue、日志、预览或截图中提交 Token、密钥、账号、客户数据、浏览记录、内部路径、未授权设计稿或个人信息。

本项目是静态 CSS、JSON、Markdown 和 HTML。仍需重点关注：

- 预览页中的不可信 HTML 或脚本注入
- 外部字体与资源供应链变化
- GitHub Actions 权限扩大或依赖劫持
- 发布包混入本地文件、凭证或受限资产
