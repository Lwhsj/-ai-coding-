# batch2 疑点与依据

官方现版字段表（FOFA 前端字段元数据）明确区分：`cert.is_equal` 是“证书颁发者和持有者是否相同”，`cert.is_match` 是“证书和域名是否匹配”，`cert.is_expired=false` 是“证书未过期”，`cert.is_valid=true` 仅是“有效证书”，所以未把未过期写成 `cert.is_valid=true`。官方帮助中心的查询语法问答还说明：单等号 `=` 为包含匹配，`==` 为绝对相同匹配，`field!=""` 可筛非空值，`type="subdomain"` 表示服务（网站类）资产；中国大陆需同时排除 `region!="HK"`、`region!="MO"`、`region!="TW"`。

- **M027-S008**：原文只写“响应信息”，但 `Content-Security-Policy-Report-Only` 是 HTTP 响应头，故优先用 `header` 而非 `banner`。依据是官方字段说明 `header` 为网站响应标头、`banner` 为协议返回信息。
- **M030-S003 / M044-S007**：按题面原样保留冒号后的空格差异（前者 `Set-Cookie:PHPSESSID` 无空格，后者 `Content-Length: 0` 有空格），因为无法在当前环境执行验证 header 原文的空白规范；若实际抓取的 header 空白被归一化，可能需要改查相邻词组合。
- **M034-S007**：用单等号按 FOFA 常见写法表达关键字匹配；若要限定证书 CN 与 `apple.com` 完全相等，可改为双等号。未额外加 `is_domain=true`，因为题面未明确要求只保留有域名资产，“域名不是 apple.com”直接由 `domain!="apple.com"` 表达。
- **M038-S009**：“证书里面只要有……都”按证书全文包含 `adobe.com` 理解，取 `cert="adobe.com"`；若题意特指“证书持有者根域名字段”，则应改用 `cert.domain="adobe.com"`。这是本批最大的语义歧义。
- **M042-S003**：两个条件必须以括号包住 OR；字段说明对 `cert` 和 `cert.subject.cn` 都支持包含匹配，故裸域及子域中的 `example.com` 文本都能由单等号命中，不需要另加通配符。
- **M028-S011 / M046-S013**：题面明确说“网站类资产”，故加入官方对应值 `type="subdomain"`；若只要求状态码或地区加无域名条件、不希望额外限定类型，可删除该子句。
