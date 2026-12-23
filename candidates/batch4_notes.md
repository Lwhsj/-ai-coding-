# batch4 疑点与简短依据

以下为最佳判断，未登录 FOFA 做线上执行验证。字段/运算符依据 FOFA 官方帮助页与官方仓库文档的可见内容（https://fofa.info/help_articles/list 、https://fofa.info/api 、FofaInfo/Awesome-FOFA）；本环境直接访问 FOFA 帮助页正文时只拿到前端壳，部分字段含义同时参照了检索结果中的 FOFA 官方页面摘要。

- **M076-S004**：`""` 查空值，`!=""` 查非空；`host` 对应访问域名。根域用 `domain*=` 通配：`?` 恰配一个字符，故 `????.com` 是四字符+.com，`*.cn` 是任意 .cn 结尾。这里假定 `domain*=` 通配匹配的是整个根域字段；若平台对通配的锚定不同，可改用高级正则 `domain~="(\\.cn|^....\\.com)$"`（`~=` 的正则写法/权限未能在官方正文中复核）。
- **M077-S009**：FOFA 字符串用双引号包裹，值内双引号写 `\"`，所以原样文本 `class="container"` 写成 `class=\"container\"`。
- **M078-S009**：按要求保留题面所示的两个反斜杠。FOFA 层每个字面反斜杠写 `\\`、每个字面双引号写 `\"`，故查询值内是 `\"exception\": \"Symfony\\\\Component\\\\...\"`。若原题材料本意是 JSON 解码后的单反斜杠，则应把每处四个减为两个。
- **M079-S006**：40.88.14.254 所在 /16 为 40.88.0.0/16。
- **M080-S006**：未依赖不确定的 IP 区间语法，直接枚举闭区间五个 IP；`&&` 与 `||` 用括号明确分组。若平台的 `ip="..."` 被当作纯子串而非类型化 IP，可把五项改成 `ip=="..."` 以避免匹配到 .10 等地址（按 FOFA 的 IP 字段语义，单等号通常已能精确到该 IP）。
- **M081-S011**：四个非空条件的两两组合共 C(4,2)=6 项，全部 OR 即“至少两项”；四项都非空时必然命中。`app="Grafana"` 为产品限定；`body_hash` 是题面“正文哈希”的字段。
- **M082-S001**：六个根域用 `domain="..."`，六个证书域用 `cert="..."`，两部分一起 OR；再 AND `cert.is_match=true`、`cert.is_valid=true`。到期字段取 `cert.not_after`，严格晚于/早于用 `>`/`<`，时间按题面原样（未做时区换算）。疑点：日期比较是否支持带空格的引号时间、索引时区及 `cert.is_match` 的准确文案，未能登录页面核对。
- **M083-S008**：Shodan 的 HTTP Server 过滤对应 FOFA `server`，`http.title` 对应 `title`。若原 `"Server: nginx"` 是 Shodan 全文短语而非字段过滤，可退用 `header="Server: nginx" && title="Welcome"`。
- **M084-S004**：`intitle`→`title`，`intext`→`body`。
- **M085-S001**：HTML login→`body="login"`；域名包含三个词之一用 `domain="..."` 的模糊匹配并以括号限定 OR。若“域名”指完整主机名而非根域，可改为 `host`。
- **M086-S006**：`web.title=""`→`title=""`；Hunter 的 `domain.suffix` 根后缀用 FOFA 根域 `domain` 近似，`!=` 写成 `!="google.com"`。疑点：Hunter 的 `domain.suffix` 与 FOFA `domain` 的取值层级可能不完全同构。
- **M087-S009**：Censys 要求同一 header 对象的 key+value；FOFA `header` 是原始响应头文本，用连续的 `Server: Tengine` / `X-Cache: MISS` 保留键值配对，优于拆成两个独立关键词。疑点：若索引归一化掉了冒号后的空格，需用 `header="Tengine" || header="MISS"` 并接受泛化。
- **M088-S004**：原串是弯引号（非法字符）且 HK 更像国家/地区代码；修为 ASCII 双引号，并用规范的 `country="HK"` 表达香港。`server=="Apache"` 保留完全匹配，`asn!="4134"` 排除 ASN。疑点：个别索引把 ASN 存为 `AS4134`，若如此应写 `asn!="AS4134"`；`asn` 是否支持 `!=` 最好实测。
- **M089-S010**：修复弯引号、全角竖线；按意图加括号：`app="HFS" && (port="80" || (port="8080" && status_code="200"))`，使 8080 的 200 限定只作用于 8080。
- **M090-S008**：Etag 原值包含双引号，写成 `\"6aa522a3-493\"`；Content-Length 值保持 1171。其余五行响应头只写“字段名+冒号”以要求存在，不带值。未写 status_code。疑点：`header` 是原文子串匹配，大小写/空白若被归一化可能影响带引号的 Etag 命中；Etag 的官方大小写也常写作 ETag。
- **M091-S009**：TCP 端口范围 0–65535，1000000 不是合法端口，不存在“开放 1000000 端口”的资产；按要求固定写不可转换。即使写出 `port="1000000"` 也只会是非法/空结果，故不采用。
- **M092-S007**：1.2.3.4.5 是五个八位组，不是合法 IPv4，也不是合法 CIDR/网段；不可转换，固定句。
- **M093-S004**：同一记录的 `country` 同时 `=US` 且 `!=US` 是矛盾式，结果必为空，无可查资产；按不可满足需求固定句。语法上可写的 `country="US" && country!="US"` 仅作说明，未放进答案。
- **M094-S004**： “最安全”没有可计算的客观定义，FOFA 也无安全评分字段；不可直接转换，固定句。
- **M095-S010**：容器内存使用率是运行时指标，FOFA 只索引网络侧资产；且题面明确无监控数据/运行时权限，不可转换，固定句。
- **M096-S001**：Jenkins 官方文档 https://www.jenkins.io/doc/book/security/services/ 的 TCP Agent Listener Port 示例原文为：`Jenkins-Agent-Protocols: ...`、`Jenkins-Version: ...`、`Jenkins-Session: ...`、`Client: ...`、`Server: ...`、`Remoting-Minimum-Version: ...`。以产品名 Jenkins 或 Remoting 开头的四个字段是 Jenkins-Agent-Protocols、Jenkins-Version、Jenkins-Session、Remoting-Minimum-Version；Client/Server 不是产品名开头故排除。每个字段名分别与 `body`（网页正文）或 `banner`（服务原始响应）OR，全部八个条件再整体 OR；无端口/版本/会话值条件。疑点：若平台对 TCP 明文诊断响应不使用 `banner` 而用别的原始响应字段，需按实际字段替换。
- **M097-S001**：网络受限（octodex.github.com 连接超时，FOFA 亦未能直接读取），未能下载 favicon 实算。最佳猜测：站点使用 GitHub 的 Octocat favicon，其 FOFA/Shodan 通用 mmh3 哈希为 `-1275113571`，故填 `icon_hash="-1275113571"`。计算口径应是 icon 原始字节按 Python `base64.encodebytes`（每 76 字符换行且末尾换行）编码后，对文本做 MurmurHash3 x86_32(seed=0) 取有符号 32 位。**此值为记忆中的 GitHub 图标哈希，未实算、未核实 octodex 当前 favicon 是否与其字节完全一致，请优先复核。**
- **M098-S001**：检索并阅读 AVL Code 案例（https://www.avlcode.cn/cases/fake-mps-domain/ ）及搜索摘要：`poliec.com` 是 police.com 的 i/e 互换误植，`msp.gov.cn` 子域嫁接模仿公安部 `mps.gov.cn`；同案还出现 `www.gov.hk.poliec.com`，两者可注册根域都是 `poliec.com`。用 `domain="poliec.com"` 可找到同基础设施/同批仿冒域（也可加 `cert="poliec.com"`）。若题意是全网找“gov.cn/gov.hk 被嫁接到非政府根域”的同样结构，而非同一团伙，可考虑 `host*="*.gov.cn.*"` 等更宽写法，但误报会明显增加，故未作为主答。
- **M099-S001**：CVE-2021-41773 是 Apache HTTP Server 的路径穿越/文件泄露漏洞（影响 2.4.49）。FOFA 产品检索用 `app="Apache HTTP Server"`。若意图是“找受影响版本资产”而非仅搜产品，可再收窄为 `server="Apache/2.4.49"`（或 `app="Apache HTTP Server" && server="Apache/2.4.49"`）；题面只问对应产品，故以产品查询为答案。疑点：FOFA 的 app 产品名可能需要以站点下拉名核实，常见显示即为该英文名。
- **M100-S001**：FOFA 的 `cert.sn` 用十进制证书序列号（多篇资料均说明需去冒号、把十六进制转十进制）。计算：去掉冒号得十六进制 `63BD83716214836EF80075356161EB06`，转十进制为 `132577581667764526475870473477991557894`；颁发者 CN 用 `cert.issuer.cn`，两项 AND。已用 Python `int(...,16)` 复核数值。
