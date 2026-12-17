"""Compile an offline reference manifest into independent shot briefs."""
import json
import re
import sys
from pathlib import Path

ROLES = dict(identity="面部身份", body="体态", hair="发型", makeup="妆容",
             outfit="服装", pose="姿态", light="光线", setting="环境")
VIEWS = dict(front="正面", left45="本人左前45度", right45="本人右前45度",
             left="本人左侧", right="本人右侧", back="正背面，不露脸")


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"重复字段：{key}")
        result[key] = value
    return result


def check(ok, message):
    if not ok:
        raise ValueError(message)


def string(value):
    return isinstance(value, str) and bool(value.strip()) and len(value.splitlines()) == 1


def compile_shots(data):
    check(isinstance(data, dict) and set(data) == {"sources", "lock", "shots"},
          "需要 sources、lock、shots 三个字段")
    check(string(data["lock"]), "缺少角色锁定描述")
    check(isinstance(data["sources"], dict), "sources 应为对象")
    owners, manifest = {}, []
    for source, roles in data["sources"].items():
        check(string(source) and source.strip() == source, "来源编号无效")
        check(isinstance(roles, list) and roles, "来源须明确用途")
        check("outfit" not in roles or len(roles) == 1, "服装参考应独立")
        for role in roles:
            check(string(role) and role in ROLES, f"未知用途：{role}")
            check(role not in owners, f"重复授权：{role}")
            owners[role] = source
        manifest.append(source + " 仅限" + "、".join(ROLES[r] for r in roles))
    check("identity" in owners, "缺少身份母版")
    shots = data["shots"]
    check(isinstance(shots, list) and shots, "至少一个镜头")
    results = []
    for shot in shots:
        check(isinstance(shot, dict) and set(shot) == {"view", "ratio", "change"},
              "镜头需 view、ratio、change")
        view, ratio, change = (shot[k] for k in ("view", "ratio", "change"))
        check(string(view) and view in VIEWS, "未知机位")
        check(string(ratio) and re.fullmatch(r"[1-9][0-9]*:[1-9][0-9]*", ratio), "画幅无效")
        check(string(change), "缺少本镜改动")
        results.append(f"单人单张，不拼图。机位：{VIEWS[view]}；目标画幅 {ratio}。"
                       f"锁定：{data['lock']}。来源：" + "；".join(manifest) +
                       "。不带入服装模特的脸、身材、姿态或背景。"
                       f"本镜：{change}。保留其余设定，遮挡的标记不移位补画。")
    return results


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("用法：python3 brief.py 控制单.json")
    try:
        doc = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"), object_pairs_hook=unique)
        print("\n\n".join(compile_shots(doc)))
    except (OSError, ValueError) as exc:
        sys.exit(f"控制单错误：{exc}")
