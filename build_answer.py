import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent

items = {}
for batch in range(1, 5):
    data = json.loads((ROOT / "candidates" / f"batch{batch}.json").read_text(encoding="utf-8"))
    for item in data:
        items[item["题号"]] = item["查询语句"]

overrides = {
    "M008-S009": 'country="DE" && region="Bayern" && city="Munich"',
    "M010-S009": 'country="NL" && cloud_name="aws"',
    "M011-S005": 'country="CN" && region="Hebei" && cloud_name="HuaWeiCloud"',
    "M022-S007": 'country="JP" && app="HIKVISION-视频监控"',
    "M023-S002": 'domain="163.com" && (host*="?.?.163.com*" || host*="*://?.?.163.com*")',
    "M038-S009": 'cert.domain="adobe.com"',
    "M040-S011": 'cert="godaddy" && domain!="godaddy.com"',
    "M055-S003": 'country="CN" && region!="HK" && region!="MO" && region!="TW" && header="Set-Cookie" && body="/admin"',
    "M067-S008": 'country="CN" && port="8888" && region!="HK" && region!="MO" && region!="TW"',
    "M070-S003": 'app="HFS" && country!="JP" && status_code="200" && title=="HFS /" && cloud_name!="aws"',
    "M071-S006": 'country="CN" && region!="HK" && region!="MO" && region!="TW" && app="Grafana"',
    "M078-S009": r'body="\"exception\": \"Symfony\\Component\\ErrorHandler\\Error\\FatalError\""',
    "M082-S001": '(domain="kuaihuoyun.com" || domain="wlhyos.cn" || domain="wlhyos.com" || domain="56ctms.com" || domain="xiaokuaikeji.com" || domain="zhihuiwuliu.org.cn" || cert.domain="kuaihuoyun.com" || cert.domain="wlhyos.cn" || cert.domain="wlhyos.com" || cert.domain="56ctms.com" || cert.domain="xiaokuaikeji.com" || cert.domain="zhihuiwuliu.org.cn") && cert.is_match=true && cert.is_valid=true && cert.not_after.after="2024-01-01 00:00:00" && cert.not_after.before="2026-08-30 18:17:49"',
    "M083-S008": 'header="Server: nginx" && title="Welcome"',
}
items.update(overrides)

# Preserve the template order from the user-provided question list.
ordered_pairs = [
    ("M001-S009", "M002-S004", "M003-S002", "M004-S003", "M005-S004", "M006-S002", "M007-S007", "M008-S009", "M009-S008", "M010-S009"),
    ("M011-S005", "M012-S009", "M013-S003", "M014-S002", "M015-S001", "M016-S006", "M017-S001", "M018-S006", "M019-S010", "M020-S005"),
    ("M021-S010", "M022-S007", "M023-S002", "M024-S005", "M025-S010", "M026-S002", "M027-S008", "M028-S011", "M029-S010", "M030-S003"),
    ("M031-S009", "M032-S010", "M033-S003", "M034-S007", "M035-S010", "M036-S007", "M037-S008", "M038-S009", "M039-S001", "M040-S011"),
    ("M041-S001", "M042-S003", "M043-S004", "M044-S007", "M045-S001", "M046-S013", "M047-S011", "M048-S001", "M049-S010", "M050-S004"),
    ("M051-S001", "M052-S002", "M053-S009", "M054-S009", "M055-S003", "M056-S008", "M057-S012", "M058-S012", "M059-S006", "M060-S010"),
    ("M061-S005", "M062-S010", "M063-S001", "M064-S004", "M065-S004", "M066-S006", "M067-S008", "M068-S005", "M069-S001", "M070-S003"),
    ("M071-S006", "M072-S008", "M073-S003", "M074-S008", "M075-S006", "M076-S004", "M077-S009", "M078-S009", "M079-S006", "M080-S006"),
    ("M081-S011", "M082-S001", "M083-S008", "M084-S004", "M085-S001", "M086-S006", "M087-S009", "M088-S004", "M089-S010", "M090-S008"),
    ("M091-S009", "M092-S007", "M093-S004", "M094-S004", "M095-S010", "M096-S001", "M097-S001", "M098-S001", "M099-S001", "M100-S001"),
]
ids = [qid for group in ordered_pairs for qid in group]

assert len(ids) == 100 and len(set(ids)) == 100
assert set(ids) == set(items), (set(ids) - set(items), set(items) - set(ids))

payload = {
    "选手名称": "",
    "参赛包编号": "pkg-08e82c8d",
    "答案": [{"题号": qid, "查询语句": items[qid]} for qid in ids],
}

out = ROOT / "答案.json"
out.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"wrote {out} with {len(payload['答案'])} answers")
