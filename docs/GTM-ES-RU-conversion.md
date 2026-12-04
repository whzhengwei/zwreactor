# 西语 / 俄语落地页 — 转化追踪配置（GTM + GA4）

落地页：`/es/` `/ru/` · 感谢页：`/es/thanks` `/ru/thanks`
容器：GTM `GTM-KPMX873K` · GA4 `G-J3QZHZ6D67`

页面已经把两件事做好，剩下的是 GTM 后台里加两个条件（我这边没有容器登录权限，这一步必须你在 GTM 里点）：

---

## 一、页面已经推送的数据

`/es/thanks` `/ru/thanks` 打开时，`dataLayer` 里会同时出现两条记录：

```js
// 1) 显式事件（供 GTM 触发器使用）
{ event: 'generate_lead', lead_locale: 'es', form_type: 'lp-es', conversion_page: '/es/thanks', page_path: '/es/thanks' }

// 2) GA4 直发事件（不依赖 GTM，即使 GTM 挂了也进 GA4）
gtag('event', 'generate_lead', { page_location: ..., form_locale: 'es', form_type: 'lp-es' })
```

`form_type` 取值：`lp-es` / `lp-ru`（可再按 `?src=` 区分渠道）。表单里还带了隐藏字段
`form_locale`、`form_page`，询盘邮件里能直接看出是哪条语言线的线索。

---

## 二、GTM 里必须做的两步

### 步骤 1：建一个数据层变量 `lead_locale`
**变量 → 新建 → 变量类型「数据层变量」→ 数据层变量名称填 `lead_locale`**
（同名再建 `form_type`，用来分语言线之外的渠道）

### 步骤 2：给「询盘转化」触发器加两个页面条件
**触发器 → 打开你现有的转化触发器（GA4 事件 `generate_lead`）→ 触发条件**

改成 **任一** 满足（`Any`）：

| # | 条件类型 | 值 |
|---|---|---|
| 1 | 页面路径 · 等于 | `/thanks` |
| 2 | 页面路径 · 等于 | `/es/thanks` |
| 3 | 页面路径 · 等于 | `/ru/thanks` |

> 注意：GTM 的「页面路径」变量**不含域名、不含 `.html`**。Cloudflare 是扩展名无关的，
> 线上真实路径就是 `/es/thanks`。本地预览时是 `/es/thanks.html`，别拿本地路径填进 GTM。

如果原触发器用的是「Page URL 包含 thanks」，那本来就覆盖了三条线，**不用改**——
但这种情况报表里分不出语言，建议按上表改成页面路径三条件，同时把 `lead_locale`
作为事件参数传给 GA4 标签（GA4 事件标签 → 参数：`lead_locale` = `{{lead_locale}}`），
这样 GA4 里按 `lead_locale` 一拆就能看到 ES / RU / EN 各自的转化数和单条线索成本。

### 步骤 3（可选）：GA4 里标记转化
GA4 → 管理 → 事件 → 把 `generate_lead` 标记为转化（若尚未标记）。
标记一次，三条语言线自动共享，不需要为 `/es/thanks` 单独建转化动作。

---

## 三、谷歌广告侧

1. **广告系列落地页 URL 必须填最终 URL**：`https://zhengweireactor.com/es/`（带尾斜杠），
   不要填 `/es`（会多一次 307）、更不要填 `/es/index.html`。
2. 最终到达网址后缀按渠道加 `?src=` 便于对账，例如 `?src=ads-es-search`。
   落地页表单会把它带进 `form_type`，邮件和 GA4 都能看到。
3. 转化动作选「GA4 导入」→ 选 `generate_lead`，主要转化，计入「每次转化费用」。
4. 语言定位：ES 广告系列定位西语（ES-419 拉美 + 西班牙），RU 定位俄语（RU/KZ/BY/UZ）。

---

## 四、上线后自检（5 分钟）

1. 打开 `https://zhengweireactor.com/es/thanks` → GTM 预览模式 → 看 `generate_lead`
   是否触发，`lead_locale` 是否为 `es`。
2. GA4 → 实时 → 看 `generate_lead` 事件是否带 `form_locale=es`。
3. 用真实邮箱提交一次表单 → 确认跳转到 `/es/thanks?src=lp-es`，邮件里
   `form_locale` / `form_page` 字段正常。
4. Search Console → 网址检查 → 输入 `https://zhengweireactor.com/es/` → 确认
   「已提交的备用网页」里出现 en / ru / x-default 三条。
