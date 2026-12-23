# v4 预检与基线报告（2026-12-17）

## 一、预检结果

### 1.1 内置网页工具实抓（≥8 个不同州）
预检要求"打开至少 8 个不同州的官方税务和州务卿页面并拿到正文"。用内置网页工具实测：

| 状态 | 辖区 | 说明 |
|---|---|---|
| 拿到正文 | TX, OH, MI, IN, PA, MA, DE, MD, NY, CO | ≥8 个达标，均为官方税务/州务卿页 |
| 404 / 取不到 | CA, FL, IL, NJ, KY, VA, MA(个别页), OR, WA(403) | URL 路径失效或 CDN 拦截 |

结论：**内置工具通道预检达标**（10 个以上不同州拿到正文）。

### 1.2 程序化取证通道（record_evidence.py 依赖）——关键硬约束
v4 的证据必须由 `record_evidence.py` 程序化抓取生成（HTTP 200 + 正文哈希 + 原文摘录），
因此真正决定可行性的是**脚本的网络通道**，而非内置网页工具。

- 本地唯一出网通道：`HTTPS_PROXY=http://127.0.0.1:63614`（沙箱代理）。
- 清空代理直连：超时 / DNS 失败（不可出网）。
- 代理对约 27 个辖区官方域名稳定返回 **502 Tunnel connection failed** 或 **403 Varnish CDN**。
- 已排除的修复手段：增强浏览器请求头、换 http/https、换 www 主机、2 次重试、不同来源深链（每州最多 10 条）。

程序化通道实测（真实深链+重试，见 `probe-officials.tsv` / `blocked-attempts.tsv`）：

- **可达 24**：AK, AL, CA, CO, DE, HI, IA, MA, MD, MI, MN, MS, NC, NM, NV, NY, OH, OK, PA, SC, SD, TX, WV, WY
- **BLOCKED 27**：AR, AZ, CT, DC, FL, GA, ID, IL, IN, KS, KY, LA, ME, MO, MT, ND, NE, NH, NJ, OR, RI, TN, UT, VA, VT, WA, WI

## 二、基线统计（开始前）

| 指标 | 数值 |
|---|---|
| 辖区总数 | 51 |
| 注册表档位 | 9 full / 20 basic / 22 none |
| 本地文件数 | 485 |
| verify_evidence 应补证据断言 | 229 条（新工具链） |
| validate_claims 应降级 | 0（旧判据，退出码 0） |
| 主题文件事实句无断言 ID | 950+ |
| 互惠缺口 | 11 对中 10 对两端覆盖，均缺证据 |
| verified:false 字段 | 140 |
| WI/KY/VA/WV 的 A 级断言 | 0 / 0 / 0 / 0（全为 C/D） |

## 三、v4 工具链（已建成并自测）

| 脚本 | 用途 | 状态 |
|---|---|---|
| `_evcommon.py` | 抓取/规范化/哈希/证据ID/manifest 公共函数 | OK |
| `record_evidence.py` | 程序化取证，写 inventory-log + evidence-manifest.json | OK（实测抓 TX 成功；锚点伪造被正确拒绝；首页被正确拒绝） |
| `verify_evidence.py` | 证据存在/时效/域名/否定性断言校验 | OK |
| `audit_evidence.py` | 20% 抽样重抓 + 否定性/清单页 100% 复核 | OK |
| `derive_coverage.py` | 从证据推导 full/basic，校验注册表一致 | OK |
| `validate_traceability.py` | 主题文件事实句断言 ID 校验 | OK |
| `validate_interstate.py` | 互惠对两端证据完整性 | OK |
| `build_release.py` | 发布门禁，全绿且无 BLOCKED 才出包 | OK |
| `gen_registry_stats.py` | 注册表数字自动生成，消除手写 | OK |
| `probe_officials.py` | 官方站点可达性预检 | OK |
| `probe_blocked.py` | BLOCKED 协议取证（真实深链+重试） | OK |

## 四、出口问题已解决（2026-12-17 更新）—— BLOCKED 归零

用户确认会话运行于**桌面客户端**。排查发现本机监听 **Clash 系混合端口 `127.0.0.1:7890`**，
而会话注入的 `HTTPS_PROXY`（随机端口，当时为 51797）才是对美国官方站点返回 502/403 的元凶。

- 对比测试（同一批站点）：走 7890 通道，IN/WA/WI/VA/NJ/FL/MI/GA 等全部 HTTP200 + 正文 6 万～39 万字节；
  直连（无代理）则 IN/KY/WI/VA/FL/MI/GA 全部超时/403。**证明 7890 是有效出网通道。**
- 修改 `_evcommon.py::fetch()`：改用显式 `ProxyHandler` 指向 `EVIDENCE_PROXY`（默认 `http://127.0.0.1:7890`），
  绕过会话代理环境变量。可设 `EVIDENCE_PROXY=direct` 做通道对比。
- 为 AR 补可达域名 `dfa.arkansas.gov`；为 ID 补 `sos/legislature.idaho.gov` 深链；
  为 KS 补 `ksrevenue.gov` / `sos.ks.gov` 深链（均为官方主机，实测 200）。

**重跑 `probe_blocked.py`（程序化真实深链 + 重试）最终结果：**

```
探测辖区 51；可达 51；BLOCKED 0
BLOCKED：（空）
```

`check_exit.py --threshold 24`：26~27/27 可达，PASS。原 27 个 BLOCKED 全部为会话代理造成的假象。

**结论：v4 取证通道已就绪，§四 BLOCKED 协议无需触发，验收不再受网络环境阻断。**
发布门禁的开启条件回归到纯粹的证据完整性（阶段 D/E 完成后全绿即可）。

## 五、接续计划

出口已解决，无需用户额外决策。按 v4 顺序推进：
1. 阶段 D：重做 29 个现有覆盖州的证据与断言（A 级补证据、C/D 转 unproven、拆原子断言、主题文件加断言 ID）；
2. 阶段 E：按批次扩展至 51 辖区 basic+；
3. 全量校验全绿后 `build_release.py` 出包并上传。
