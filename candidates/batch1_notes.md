# batch1 疑点与依据

依据：FOFA 官网当前查询语法数据（fofa.info 前端 grammar 数据，版本 5.5.33）、FOFA API 字段说明；`=` 为包含式匹配，`==` 为完全匹配，`*=` 为通配符匹配（需个人版及以上，`*`/`?`）。

- **M005**：`domain` 官方释义是“根域名”，`host` 是主机名。按题面“域名里带有”选 `domain="vpn"`；若本意是任意主机名含 vpn，应改为 `host="vpn"`。疑点：两种理解结果集不同。
- **M006–M008**：地理字段用官方文档明确支持的 ISO 国家代码（GB/KR/DE/US/JP/NL/CN）。`region` 官方只支持英文名及中国地区中文名，故用英文。疑点：`Gangwon-do` 的罗马字写法（FOFA 也可能存 `Gangwon`）；`München` 按官方“城市英文名称”转为 `Munich`，`Bavaria` 为英文州名。若执行结果为空，可尝试 `region="Gangwon"`、`city="München"`。
- **M010**：云厂商 `cloud_name` 文档只给出 `Aliyundun` 示例，未给完整枚举；实际结果见过小写 `azure`。用 `Amazon` 与 `aws` 做 OR 覆盖两种常见存法，仍未确认 Amazon 在 FOFA 的确切 `cloud_name` 字面值。
- **M011**：`cloud_name` 对华为的确切字面值不确定（可能 `Huawei Cloud`/`HuaweiCloud`/`huawei`/`华为云`）；单等号是包含匹配，`cloud_name="Huawei"` 可覆盖含 Huawei 的形式，另加中文 `华为云`。`region="Hebei"` 依据官方英文省名示例（如 `Zhejiang`）；公共页一次探测未返回有效计数，不能据此定论。
- **M013**：用括号固定 `(title || body)` 的优先级；`country!="CN"` 使用官方支持的国家代码；`after="2026-08-01"` 是更新时间筛选。`after` 为个人版及以上字段。保守使用题目原始大小写。
- **M015**：题面虽是问答口吻，但 FOFA 确有 `socks5` 协议识别，且社区查询使用 `protocol=="socks5"`；按“写出可搜该版本的 Query”填 `protocol="socks5"`。若按“无法转换的纯能力咨询”理解，则可能应为固定不可能的答案；这是本批最大语义歧义。
- **M017 / M020**：区分 `protocol`（应用层）与 `base_protocol`（传输层）；“TCP 协议的数据”映射 `base_protocol="tcp"`；FTP 同时限定两个字段。`base_protocol` 官方示例支持 `tcp`/`udp`。
- **M018 / M019**：协议名按 FOFA `protocol` 的小写惯例猜测为 `snmp`、`memcached`；未逐一确认这两个协议在 FOFA 的枚举存在。
- **M022**：海康威视的确切产品指纹名不确定。`app="Hikvision"` 是传统 FOFA 指纹写法，`product="Hikvision"` 是新字段写法；用 OR 覆盖，可能比单一参考集略宽。若只要摄像头而非全部海康产品，无法从题面确认更窄的门类值。
- **M023**：FOFA 支持 `*=` 的 `?` 通配符（单个字符），故将“恰好两级、每级一个字符”映射为 `?.?.163.com`。官方 `host` 实际值可能带 `http(s)://`，因此同时加 `*://?.?.163.com` 形式；带端口的 host 仍可能漏。若评测环境无个人版权限，通配符查询可能不能执行。未用正则（官方 grammar 未列正则运算符）。
- **M025**：官方查询语法当前只列 `category`（示例 `category="服务"`），`product_category` 只出现在 API 返回字段说明中、未出现在 grammar 查询字段里；因此用 `category="中间件"`。疑点：若较新环境已开放 `product_category` 查询，“产品门类”更直接的写法可能是 `product_category="中间件"`；门类值也可能不是中文“中间件”。无法确认，故按现有官方 query grammar 保守选择。
- **M024**：`product.version` 官方标注 beta，且支持单独作为条件；题目明确不限定产品，故未强行拼接 `product`。可能需商业版权限。
