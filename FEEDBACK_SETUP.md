# 问题反馈中心 · 第一阶段

已提供投稿页面、机场预选入口、草稿下载、Cloudflare Pages Function 和 D1 表结构。当前未部署、未绑定数据库，无数据时不会显示虚构投稿。

## Cloudflare Pages 接入

本目录 `functions/api/feedback.js` 使用 **Cloudflare Pages Functions** 路由。若当前 GitHub 仓库部署到 GitHub Pages、Cloudflare 仅做代理，该文件不会执行，需要改用 Cloudflare Pages 部署或单独部署 Worker；不应仅把 DNS 切换视为已启用后端。

1. 在 Cloudflare 创建 D1 数据库 `speedrank-feedback`。
2. 在 D1 控制台执行 `schema.sql`。
3. 为 Pages 项目的生产环境和预览环境分别配置 D1 绑定，变量名 `DB`。预览使用独立测试库。
4. 使用现有静态输出目录部署，并确认 Functions 已部署。GET `/api/feedback` 返回 `configured: true` 后表单开放。
5. 在 Cloudflare 配置 `/api/feedback` POST 的速率限制和防刷规则；正式公开前接入 Turnstile 服务端校验。当前仅有蜜罐、同源检查、输入校验和请求大小限制，不等同完整防刷。

`wrangler.toml` 是数据库绑定示例，填入真实数据库 ID 后再使用 CLI；勿在代码中放 API Token。

## 审核与后续

投稿仅写入 `pending`；本阶段没有公开读接口、博主后台、机场认证、附件上传或投稿者查询凭证。可在 D1 控制台查看待审核文字记录，但不要向前端提供数据库凭据。发布系统接入前修改 `published` 状态也不会自动生成页面。

不收集联系方式和附件；公开昵称、描述与网络环境都需人工脱敏。本阶段没有承诺投稿者回访能力，后续需增加随机查询凭证（仅保存哈希）和补充信息接口。

上线验收：未绑定时显示未开放；有效投稿只进入 pending；无效机场、未授权、跨域请求被拒绝；公开页面不得泄露未审核记录。
