"""把 Cherry Studio 的 provider/模型指向 harness 记录代理（:1235）。

只在 Cherry Studio 未运行时执行——它运行时会用内存里的配置覆盖数据库。
所有写入都是 INSERT OR REPLACE，不动其它 provider；跑前已另存备份。
"""

import json
import sqlite3
import time
from pathlib import Path

DB = Path(r"C:\Users\pamphile\AppData\Roaming\CherryStudio\Data\cherrystudio.sqlite")
PID = "harness-lm"
BASE = "http://127.0.0.1:1235/v1"
NOW = int(time.time() * 1000)

MODELS = [
    ("huihui-qwen3.5-35b-a3b-abliterated", "qwen3.5-35B-A3B Q4_K_M（主档）", 32768, 4096),
    ("qwen3.5-27b", "qwen3.5-27B Q4_K_M（对照档）", 32768, 4096),
]


def main() -> None:
    con = sqlite3.connect(DB)
    try:
        con.execute(
            "INSERT OR REPLACE INTO user_provider"
            "(provider_id,preset_provider_id,name,logo_key,endpoint_configs,"
            " default_chat_endpoint,api_keys,auth_config,provider_settings,"
            " is_enabled,order_key,created_at,updated_at)"
            " VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)",
            (PID, PID, "LM Studio（harness 记录代理）", "lmstudio",
             json.dumps({"openai-chat-completions": {"baseUrl": BASE}}),
             "openai-chat-completions", json.dumps(["local"]), "{}", "{}",
             1, "a01", NOW, NOW))

        for model_id, name, ctx, out in MODELS:
            con.execute(
                "INSERT OR REPLACE INTO user_model"
                "(id,provider_id,model_id,preset_model_id,name,description,\"group\","
                " capabilities,input_modalities,output_modalities,endpoint_types,"
                " context_window,max_input_tokens,max_output_tokens,supports_streaming,"
                " reasoning,parameters,pricing,is_enabled,is_hidden,is_deprecated,"
                " order_key,notes,created_at,updated_at,input_modalities_explicit,custom_parameters)"
                " VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                (PID + "::" + model_id, PID, model_id, model_id, name,
                 "本地 LM Studio，经 :1235 记录代理转发到 :1234",
                 "harness",
                 json.dumps(["tool_call"]),
                 json.dumps(["text"]), json.dumps(["text"]),
                 json.dumps(["openai-chat-completions"]),
                 ctx, None, out, 1, None, None, None,
                 1, 0, 0, "a01", None, NOW, NOW, 1, None))
        con.commit()

        print("已写入 provider:", con.execute(
            "select count(*) from user_provider where provider_id=?", (PID,)).fetchone()[0])
        for row in con.execute(
                "select id,name,context_window from user_model where provider_id=?", (PID,)):
            print("  模型:", row)
    finally:
        con.close()


if __name__ == "__main__":
    main()
