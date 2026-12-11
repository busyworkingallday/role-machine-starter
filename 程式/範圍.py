# 範圍：角色機的自動檢查只管「工作資料夾」底下開的視窗
# 其他資料夾（寫程式的 repo、自動化任務）開的 Claude Code 視窗，所有角色機 hook 直接放行、不提醒、不擋
# 讀不到設定或 hook 沒給 cwd 時，照原本行為（當作在工作資料夾裡）
import json, os


def 在工作資料夾(cwd):
    try:
        root = json.load(open(os.path.expanduser("~/.claude/角色機設定.json"), encoding="utf-8")).get("root") or ""
    except Exception:
        return True
    if not root or not cwd:
        return True
    r = os.path.realpath(os.path.expanduser(root))
    c = os.path.realpath(os.path.expanduser(cwd))
    return c == r or c.startswith(r + os.sep)
