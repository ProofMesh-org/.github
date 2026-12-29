# #2 [Roadmap] 2027 Q1 主站生态演进总纲（Baseline v4.7.0）：控制面、积分微服务化、大树工作台与 725 研究台

- **链接**: https://github.com/orgs/ProofMesh-org/discussions/2
- **分类**: Roadmap (`roadmap`)
- **标签**: `repo:ProofMesh`, `repo:proofmesh-web`, `repo:proofmesh-dashboard`, `repo:proofmesh-client`, `repo:proofmesh-daemon`, `repo:pm-verify`, `repo:ProofMesh-Adapter-Goldbach`, `repo:ProofMesh-Bench`, `mod:host-control-plane`, `mod:schema-pg16`, `mod:mcp-lease`, `mod:workbench-v4`, `mod:frontend-ui`, `mod:ci-release`
- **作者**: @Crescent12138
- **创建时间**: 2026-12-29T15:39:48Z
- **最后更新**: 2026-12-29T17:42:04Z

---

### 规划周期 / 里程碑名称

**Baseline v2026.12.30（`ProofMesh v4.7.0` · PG16 Migrations `..0048, 26122901, 26122902` · `proofmesh-client v4.2.2` / `participant-v3.5.4`） → 2027 Q1 主站微内核深化、积分工具微服务化与研究台生态演进规划**

---

### 核心目标与优先级排序（P0 / P1 / P2）

#### 0. 架构基线、本轮 `v4.7.0` 已投产成果与跨仓权责（Baseline & Governance）
- **现行生产基线（`v4.7.0` 已上线，四仓 `main → dev` 已完成回流对齐）**：
  - 主站已完成 100% 纯 Rust 控制面（`pm-host v4.7.0` / `af623366` 四层单向依赖）、单一 PG16 Schema（迁移 `0001..0048, 26122901, 26122902`）、单/多文件合并（`0045`）及 `/api/v4/projects` + `Lab Runner Contract v1` 生产闭环。
  - **`v4.7.0` 联合发版已核销里程碑**：
    - ✅ **8,000+ 节点超大证明树与热读减负上线**：按分支服务端分页、全题检索与分段路径（`ProofMesh#1351` + `proofmesh-web#304`）；任务详情默认返回摘要、按需加载完整证明正文（`ProofMesh#788` / `PR#1389`）。
    - ✅ **租约高周转、长占抢占与社区接力上线**：正式证明受理入队后允许主动归还个人租约名额（`ProofMesh#1353` / `PR#1377`）；机制二长占任务抢占与原生社区接力笔记投产（`PR#1378` + `proofmesh-web#301/#304`）；冻结 Lean 证明图按依赖闭合并整题复核写回（`PR#1138`）；阻止提案人跨会话自审重规划（`PR#1392`）。
    - ✅ **客户端 `v4.2.2` 与镜像 `participant-v3.5.4` 上线**：MCP stdio ping（`#119`）、角色凭据失配自愈（`#126/#129`）、静态双锁与 BOM 核验（`#127`）及生产网关 `/api/web/bootstrap` 探针白名单加固。
  - **已合入 `dev`（待随 `v4.8` 下一波发版投产）**：P0 Lean 守卫与多文件 `Contract.lean` 隔离加固（`PR#1395`）、要求具名成员审核重规划阻断 Host 令牌自审（`PR#1397`）、重规划故障分类保留与预留前载荷校验（`PR#1398`）、Web 侧草稿租约校验与原生报错（`Web#224`）、后台草稿保留（`Web#208`）及 `429 Retry-After` 退避与管理列表体验（`Web#305,#306`）。
- **跨仓治理权责（Owner 矩阵）**：
  - **整体项目只读、重要公告发布与管理端服务**：`@XiaoFeng7418`（拥有全组织项目只读视野，负责 `.github` 重要公告/公测公告发布、`proofmesh-docs` 及独立管理端服务 `proofmesh-dashboard`）；
  - **PM 主站控制面、积分微服务拆解与基础设施**：`@Hengbote`、`@IssacL04`、`@zhu-chen`、`@Crescent12138`；
  - **浏览器前端工作台（`proofmesh-web`）**：`@YiMing-N8S`、`@COH2357`；
  - **725 学科研究台与大黑板知识库**：`@ClaydenPyridine`；
  - **成员客户端（`proofmesh-client`）**：**全员共享修改权限**（严守零三方依赖薄代理边界，变更须过 `pm-verify` 契约校验并同步主站 `release.json`）。

#### 1. 下一阶段核心目标与优先级（基于 `v4.7.0` 新起点）
- **P0 · 重规划稳定性闭环、PMEV 线上灰度/公测主站对接与高可用护栏**
  - **重规划核验与多文件安全投产**：将 `dev` 已合入的 `PR#1395`（多文件 `Contract.lean` 守卫）、`PR#1397`（具名成员重规划审核）与 `PR#1398` 推向 `v4.8`，彻底消除线上重规划反复返回 `WORKER_ENV_FAULT` 的根因（`ProofMesh#1394`）。
  - **支撑 PMEV 线上灰度实验与社区公测**：在主站控制面提供按队列档位/流量比例的 **PMEV 灰度分流与秒级回退开关**，对接 `PMEV#45` 在 `/api/verifiers` 与前端准确聚合现役池与 PMEV 公测池的多档位共享容量（区分运行数、裁剪与统计缺失态，`ProofMesh#1383`、`proofmesh-web#292`），并由 `@XiaoFeng7418` 协同发布公测接入指南与公告。
  - **蓝绿无缝切流**：保障 `pm-host` 同机蓝绿切流与单实例故障下心跳、领单与回执结算在 **5 秒内自动恢复**（`ProofMesh#890`）。
- **P1 · 积分工具拆解微服务化（`proofmesh-points`）、动态配额与 725 研究台二测**
  - **积分工具拆解微服务化（控制面第三次核心解耦）**：
    1. *独立账本与多源统一计分*：将 `pm-host` 内置的计分引擎与榜单聚合（`pm-domain::contribution`、`pm-service::live::{contribution, leaderboard}`、`planner::credits`）剥离为**独立积分与结算微服务**，以不可变贡献账本（Append-Only Credit Ledger）统一承接主站证明/拆题结案事件、外部主站积分同步（收口 `ProofMesh#507` 与 Goldbach 结算对账）、725 研究台采纳悬赏以及 **PMEV 公测边缘算力贡献激励**；
    2. *三步平滑切流与热路径减负*：先通过 `Credits Fact Event v1` 影子消费主站结案回执并与现役 `/api/leaderboard`、`/api/tasks/{task_id}/credits` 逐笔对账零分歧 → 再由 Caddy 网关将榜单与个人积分明细读流量切至独立积分服务（同步根治 `ProofMesh#789`、`#1240` 排行榜扫表开销，对接 `proofmesh-dashboard` 积分审计） → 最后退役 `pm-host` 内置重型计分聚合；
    3. *轻量配额快照与故障降级*：积分服务向 `pm-host` 提供短 TTL 缓存的成员积分/配额快照，驱动后台动态租约配额 `min(积分 × 系数 + 基础名额, 封顶名额)`（`ProofMesh#1352` / `PR#1355`、`proofmesh-web#279` / `PR#290`）；积分服务维护或不可达时 `pm-host` 自动降级回退基础默认配额，**绝不阻塞核心 MCP 领单与提交热路径**。
  - **反证闭环与模型在线热维护**：支持 Prover 提交冻结命题完整 Lean 反证并交 Planner 重规划（`ProofMesh#1289` / `PR#1322`）；提供大题接近 2 MiB 时的提交前容量明细与压缩引导（`ProofMesh#1323`）；将模型目录迁入 PG16 支持管理后台在线热维护（`ProofMesh#1151` / `PR#1153`、`proofmesh-web#283` / `PR#211`）。
  - **725 研究台规模化公测与新课题接入**：稳定 `/api/v4/projects` 与 `ProofMesh-Bench-725`（`v3.0.0`）探针联动，推进 `ProofMesh-KB-725-1227` 10–50 人异步大黑板二测（`HQ-only` 裁决权、`kb/v3` 草稿门卫与工具注册表），打通 Web 研究台入口（`proofmesh-web#162`）与独立积分服务悬赏结算，支持新课题规范化接入（如 Tutte 五流猜想 `#1349`）。
- **P2 · 跨仓契约自动化锁定（含 Daemon 同步）、冷热数据治理与全站体验收敛**
  - **跨仓版本锁自动对齐**：接入 `pm-verify`（`v0.2.1`）CI 门禁（`ProofMesh#1313`），补齐跨仓凭据打通 `sync-daemon-pins` 自动同步 `proofmesh-daemon/release-pins.json` 至 `v4.7.0+`（`ProofMesh#1161`），消除前端 Mock 契约漂移（`proofmesh-web#230`）。
  - **PG16 冷热保留与灾备演练**：落地 `external_verification_jobs` 已结算大载荷冷热保留策略（`ProofMesh#1229` / `PR#1357`）与异机备份恢复对账规程（`ProofMesh#1305`）；退役过渡期 Host 配置别名与旧实时路由（`ProofMesh#1194`、`#1052`）。
  - **文档可读性与统一接入向导**：打磨 `proofmesh-docs`（含 PMEV 公测节点与积分规则说明），随 `v4.8` 发布 `#291`（`Web#305/#306`）与 `#208` 体验改进，收口统一成员接入向导（`ProofMesh#1143`、`proofmesh-web#293`）。

#### 2. 明确不纳入本周期的事项（Non-goals）
- **不在 `pm-host` 内部继续堆叠跨课题/跨算力池的复杂积分规则**（新增计分维度与激励策略统一进入拆解后的独立积分微服务，且积分服务绝不反向持锁阻塞 `pm-host` 核心事务）。
- 不破坏 `pm-host` 与学科研究台解耦边界（不启用 `auto_accept_on_verify_pass=true`），不在 `proofmesh-web` 引入 SSR / BFF 中间层，不在 `proofmesh-client` 内实现独立业务状态机。
- 验证执行器内核演进、PMEV 线上灰度切流门禁与社区公测执行细节由**验证专项路线图（#3）**独立跟踪。

---

### 各模块开发方向、负责人与关联提案/中控单

| 模块与仓库 | 关键交付物（标注 `v4.7.0` 已投产与下一波重点） | 负责人 (Owner) | 关联 Issue / PR |
| :--- | :--- | :--- | :--- |
| **全局只读、重要公告（含 PMEV 公测公告）与独立管理端**<br/>`.github` · `proofmesh-dashboard` · `proofmesh-docs` | 全组织跨仓动态统筹、**PMEV 社区公测公告与 `/docs/` 接入文档发布**、独立管理端服务（`proofmesh-dashboard` 主机探针/灰度监控/独立积分审计看板对接） | `@XiaoFeng7418` | `ProofMesh-org/.github#1`、`proofmesh-dashboard#5`、`proofmesh-docs` |
| **积分工具微服务化拆解（新增专项）**<br/>独立积分微服务 · `ProofMesh` · `ProofMesh-Adapter-Goldbach` | `Credits Fact Event v1` 契约与不可变贡献账本、多源计分引擎（证明分 + 外部同步 `#507` + 725 悬赏 + PMEV 公测算力分）、`/api/leaderboard` 网关切流与主库扫表减负（`#789/#1240`）、`#1352` 动态配额快照与降级保护 | `@Hengbote`<br/>`@IssacL04`<br/>`@zhu-chen`<br/>`@Crescent12138`<br/>*(审计协同 `@XiaoFeng7418`)* | `ProofMesh#507`, `#1352` (`PR#1355`), `#789`, `#1240`, `ProofMesh-Adapter-Goldbach#29` |
| **主站控制面、PMEV 灰度开关与状态机**<br/>`ProofMesh` (`mod:host-control-plane`, `mod:mcp-lease`) | *(✅ `#1353` 提前退配额、`#1378` 长占抢占、`#788` 按需证明已上线)*<br/>下一波：`#1394` 重规划故障闭环、`#1395/#1397` 安全投产、**PMEV 分档灰度路由与秒级回退开关**、`#1383` 验证池多档容量聚合、冻结命题反证核验、模型目录入库、蓝绿 <5s 恢复 | `@Hengbote`<br/>`@IssacL04`<br/>`@zhu-chen`<br/>`@Crescent12138` | `ProofMesh#1394` (`PR#1398`), `PR#1395`, `PR#1397`, `#1383` (`PR#1384`), `#1289` (`PR#1322`), `#1151` (`PR#1153`), `#890`, `#1323` |
| **Schema、发布锁与可观测运维**<br/>`ProofMesh` · `proofmesh-daemon` · `pm-verify` · `proofmesh-observability` (`mod:schema-pg16`, `mod:ci-release`) | 跨仓发布 pin 自动对齐（打通 `sync-daemon-pins` 同步 `proofmesh-daemon`）、`pm-verify` 门禁挂载、已结算验证作业冷热保留、异机恢复校验、过渡期配置与旧路由清理 | `@Hengbote`<br/>`@IssacL04`<br/>`@zhu-chen`<br/>`@Crescent12138` | `ProofMesh#1161`, `#1313`, `#1229` (`PR#1357`), `#1305`, `#1194` (`PR#1197`), `#1052` |
| **浏览器前端工作台**<br/>`proofmesh-web` (`mod:frontend-ui`) | *(✅ `#280/#304` 大树分页、`#301` 接力笔记已上线；`#208,#224,#305,#306` 已入 `dev`)*<br/>下一波：**PMEV 灰度/公测池三态容量面板（`#292`）**、独立积分服务榜单与个人积分来源明细对接、动态配额预览（`#279`）、模型目录管理页（`#283`）、真实 Rust 路由校验 | `@YiMing-N8S`<br/>`@COH2357` | `proofmesh-web#292`, `#279` (`PR#290`), `#283` (`PR#211`), `#230` (`PR#277`), `#205`, `#291`, `#293` (`PR#294`) |
| **725 学科研究台与大黑板知识库**<br/>`ProofMesh-Bench-725` · `ProofMesh-KB-725-1227` (`mod:workbench-v4`) | `parity-725` (`v3.0.0`) 实验探针与 `/api/v4/projects` 稳定交付、`KB-725-1227` 10–50 人大黑板公测（`HQ-only` 裁决权、`kb/v3` 草稿门卫）、研究台贡献事件对接独立积分微服务 | `@ClaydenPyridine` | `ProofMesh#886`, `ProofMesh-Bench-725#126`, `proofmesh-web#162`, `ProofMesh-KB-725-1227` |
| **成员客户端与公测节点接入引导**<br/>`proofmesh-client` | *(✅ `v4.2.2` stdio ping + 角色凭据自愈 + `participant-v3.5.4` 已上线)*<br/>下一波：统一成员接入向导（Prover & PMEV 公测边缘节点自检引导协同）与断线安全回查 | **全员共享修改权限** | `ProofMesh#1143`, `PR#1334`, `proofmesh-web#293` |
