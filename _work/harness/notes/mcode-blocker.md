# mcode 环境阻塞记录（2026-12-10）

## 现象
- `mcode exec` 能接上本地模型（provider 连通测试通过，35B 热态 7s）
- 但任何需要读写文件的任务都会卡死（420s 无输出，被 SIGTERM）

## 证据链
1. 代理记录显示它用 PTC（run_code）执行 bash，每个子进程返回：
   `PTC child bash (...) finished with failed`
   首次错误：`<ptc_error code="guest_error">'require' is not defined at <anonymous> (run_code.js:1)`
2. 模型随后开始编造"文件已成功读取"，进入无限重试循环（每 5s 一轮请求）
3. 用 `--no-ptc` 绕过 PTC 后，被安全策略拦住：
   `reg.exe (C:/WINDOWS/System32/reg.exe)` 在 Program Blacklist 中
   该拦截无法从命令行绕过，需用户在 安全中心 → 命令安全 → 程序黑名单 里移除

## 结论
T1 判 0 **不是模型能力问题**，是工具链没起来：它根本没读到 cart.py，答案是从题面猜的。
这必须记为 `crash`（环境失败），不能记成 0。
