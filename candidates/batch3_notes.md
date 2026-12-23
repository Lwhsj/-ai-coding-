# batch3 语法核对与逐题疑点

核对时间：2026-12-23。主要依据：`https://fofa.info/api` 附录字段表；fofa.info 首页当前“查询语法”内嵌数据（官方前端 bundle `B8wIqCNN.js`，含每个字段的示例与支持的运算符）；官方 GitHub FofaInfo/Awesome-FOFA 的 fuzzy-search 文章；web_search 返回的 FOFA 语法说明。未登录实测结果集。

通用结论：
- `=` 为包含匹配，`==` 为完全匹配，`!=` 为不匹配，`*=` 为通配符模糊匹配（如 `host*="*test*.baidu.com"`）；`&&`、`||` 可用 `()` 分组。本批所有“或”组均加括号，避免优先级歧义。
- 官方查询字段是 `category`（分类，示例 `category="服务"`）。`product_category` 只是 API 返回字段/结果表列名（“分类/产品/版本”），不是查询字段，故 M066 用 `category="邮件系统"`。`app` 是 FOFA 规则指纹，`product` 是产品名；本批 WordPress/Grafana/HFS/Nginx/WAF 均按 `app` 写（同包 M089 的示范原查询即为 `app="HFS"`）。
- `is_domain`、`is_ipv6`、`is_cloud`、`cert.is_valid` 等布尔值，官方示例为不加引号的 `true`/`false`；`is_ipv6=false` 官方释义“筛选是 ipv4 的资产”。
- 官方没有可直接查询的 `cert.not_after` 字段，只有 `cert.not_after.after="日期"` 与 `cert.not_after.before="日期"`（另有 `cert.is_valid`、`cert.is_expired`）。本批“证书有效/当前有效”采用 `cert.is_valid=true`；若标准答案理解成“未过期”，可换 `cert.is_expired=false`。
- 时间/网络限制：网页端搜索需登录且返回 429，未能以结果数验证下列取值。以下为最佳判断。

逐题：

- **M051-S001**：依据：`country`、`org`、`port`、`title` 均为官方字段；“标题完整为”用 `==`。疑点：OVH 的 org 实际值可能带 ASN 后缀，用子串 `org="OVH SAS"` 覆盖；置信高。
- **M052-S002**：依据：`domain` 为根域名，`app` 为 FOFA 规则指纹。疑点：用 `domain=".io"`（带点避免命中 radio.com 之类）而非 `host=".io"`；若答案按 host 口径也应等价覆盖 .io 站点。置信中高。
- **M053-S009**：依据：官方 `city` 示例为英文 `city="Hangzhou"`，故写 `city="Xiamen"`；`status_code="200"`、`port="80"`。疑点：官方城市只说明英文名，若实际数据存中文“厦门”则需换；按官方示例选英文。
- **M054-S009**：依据：`country="GB"`（ISO 代码）、`org` 组织、`body` 正文。疑点：DigitalOcean 的完整 org 常为 `DigitalOcean, LLC`，用子串 `org="DigitalOcean"` 覆盖；英国代码按 ISO 用 GB。置信中高。
- **M055-S003**：依据：`header` 响应头、`body` 正文、`country="CN"`。疑点：“中国大陆”是否还要 region 排除港澳台题面未说，未额外加排除（以免偏离）。置信高。
- **M056-S008**：依据：`domain` 根域，`body`/`header`；四项正文与一项响应头全部 OR 括在同一组再与 domain 做 AND。无疑点；中文“管理”按原词。
- **M057-S012**：依据：`ip` 支持网段（CIDR），`status_code`、`body` OR 组。疑点：未显式加 `type="subdomain"`（“网页”）；因 status_code/body 已只可能命中网站类资产，加否应等价。
- **M058-S012**：依据：访问地址→`host`（主机名；官方语法无 url 字段），主域→`domain`，CNAME 根域→`cname_domain`，证书全文→`cert`，证书域名→`cert.domain`；五处 OR + `country="DE"`。置信高。
- **M059-S006**：依据：`cert.sn="1"`，`cert` 为证书全文，五个关键词 OR。疑点：`cert="TAK"` 本身已包含 ATAK/WinTAK，但仍逐项列出以保持题意；不影响正确性。
- **M060-S010**：依据：`ip="113.247.228.0/24"`，`port` 四个值 OR 括注。置信高。
- **M061-S005**：依据：`is_ipv6=false` 为官方示例写法；`title` 的 Sign in/Login OR 用括号后与 port、is_ipv6 做 AND。置信高。
- **M062-S010**：依据：官方 `is_cloud=true` 释义“筛选是云服务的资产”；`country="NZ"`；port 两个值 OR 括注。置信高。
- **M063-S001**：依据：`banner` 可多次子串匹配，`(banner="IIS" && banner="1.") || header="IIS"`；括号保证响应头分支不被 AND 误约束。置信高。
- **M064-S004**：依据：`is_domain=true`、`cert.is_valid=true`；title 的“大学/学部/研究”与 body 的“入学案内/学生”全部 OR；`country="JP"`、port 443、status_code 200。疑点：证书“有效”也有 `cert.is_expired=false`/时间边界写法，按官方释义选 `cert.is_valid=true`。
- **M065-S004**：依据：`domain="baidu.com"`（主域内）；title/API 等五个 OR、子域名关键词用 `host` 六个 OR 全括。疑点：“子域名中有”按普通子串 `host="api"` 等处理，而非通配 `host*="api*.baidu.com"`；若要求标签前缀需改通配写法。
- **M066-S006**：依据：分类查询字段是 `category`（`product_category` 仅为 API 返回列名）；`title="Mail"`、`country!="US"`。疑点：分类值“邮件系统”需实际数据确认大小写/词形，按官方分类中文值填写。
- **M067-S008**：依据：`country="CN"`、`port="8888"`；`region` 官方支持中文（中国地区），用 `region!="香港" && region!="澳门" && region!="台湾"` 排除。疑点：FOFA 若把港澳台标成 `country="HK"/"MO"/"TW"`，则 `country="CN"` 本就不含，排除条件无害；地区值中文名称按常见写法。
- **M068-S005**：依据：`body="Jenkins"` 与 `title!="Jenkins"` 同一关键词。置信高。
- **M069-S001**：依据：`country="TW"`、`asn="20940"`、`port="443"`、`tls.version="TLS 1.3"`（官方示例原文）、`cert.issuer.org` 为“证书颁发者的组织”，两个 != 排除。疑点：Let's Encrypt/ZeroSSL 的组织精确拼写与撇号按英文值直写在双引号内；需结果集实测。
- **M070-S003**：依据：`app="HFS"`（官方既有示例），`country!="JP"`、`status_code="200"`、`title=="HFS /"` 完整匹配；排除云用 `cloud_name`。疑点：亚马逊云在 FOFA `cloud_name` 的枚举值无法离线确认，已同时写 `cloud_name!="Amazon"` 与 `cloud_name!="AWS"` 覆盖两个常见标签；可能还有别名。未加 `is_cloud=true`（题意只要求排除亚马逊云）。
- **M071-S006**：依据：`country="CN"` + `region` 三个中文排除 + `app="Grafana"`。疑点：Grafana 也可能用 `product="Grafana"`，此处沿用 app 规则；港澳台 region 同 M067 的疑点。
- **M072-S008**：依据：`domain=".edu.ar"`（带点确保 .edu.ar 后缀）+ port 80/443 OR + `app!="Nginx"`、`app!="WAF"`。疑点：“服务是 Nginx 和 WAF”可能指 `product` 或 `server` 字段；按最常见 app 指纹与 WAF 产品标记写，若按 Server 头应改 `server!="nginx"`；`.edu.ar` 也可用 `host=".edu.ar"`。
- **M073-S003**：依据：`ip="1.1.1.1"` + `is_domain=true`（官方“筛选拥有域名的资产”）。置信高。
- **M074-S008**：依据：`cert.domain="aliyun.com"`（证书持有者根域）、`cert.is_valid=true`、`is_domain=false`。疑点：“当前有效”也可理解成 `cert.is_expired=false` 或用 `cert.not_after.after="<今天>"` 限定；未给日期，按官方有效证书字段 `cert.is_valid=true` 写。
- **M075-S006**：依据：`country="CN"`、`is_domain=true`、`header="x-qiniu-zone"`、`domain!="qiniudn.com"`（主域）。疑点：header 值大小写按题面原样；`country="CN"` 未额外排港澳台（题面只说中国）。
