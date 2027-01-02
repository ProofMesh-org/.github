# #2 [Roadmap] 2027 Q1 主站生态演进总纲（Baseline v4.7.0）：控制面、积分微服务化、大树工作台与 LAMPAS 研究台

- **链接**: https://github.com/orgs/ProofMesh-org/discussions/2
- **分类**: Roadmap (`roadmap`)
- **标签**: `repo:ProofMesh`, `repo:proofmesh-web`, `repo:proofmesh-dashboard`, `repo:proofmesh-client`, `repo:proofmesh-daemon`, `repo:pm-verify`, `repo:ProofMesh-Adapter-Goldbach`, `repo:ProofMesh-Bench`, `mod:host-control-plane`, `mod:schema-pg16`, `mod:mcp-lease`, `mod:workbench-v4`, `mod:frontend-ui`, `mod:ci-release`
- **作者**: @Crescent12138
- **创建时间**: 2026-12-29T15:39:48Z
- **最后更新**: 2026-12-29T17:52:27Z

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
  - **PM 主站控制面、积分微服务拆解与基础设施**：`@Hengbote`、`@IssacL04`、`@zhu-chen`、`@Crescent12138`（积分微服务协同 `@XiaoFeng7418` 管理端审计）；
  - **浏览器前端工作台（`proofmesh-web`）**：`@YiMing-N8S`、`@COH2357`；
  - **LAMPAS 学科研究台与大黑板知识库**：`@ClaydenPyridine`；
  - **成员客户端（`proofmesh-client`）**：**全员共享修改权限**（严守零三方依赖薄代理边界，变更须过 `pm-verify` 契约校验并同步主站 `release.json`）。

#### 1. 下一阶段核心目标与优先级（基于 `v4.7.0` 新起点）
- **P0 · 重规划稳定性闭环、PMEV 灰度公测切换对接与高可用护栏**
  - **重规划核验与多文件安全投产**：将 `dev` 已合入的 `PR#1395`（多文件 `Contract.lean` 守卫）、`PR#1397`（具名成员重规划审核）与 `PR#1398` 推向 `v4.8`，彻底消除线上重规划反复返回 `WORKER_ENV_FAULT` 的根因（`ProofMesh#1394`）。
  - **配合 PMEV 线上灰度试用与公测替旧**：主站提供简洁可靠的验证器灰度切换与回退配置，配合 `PMEV#45` 在 `/api/verifiers` 与前端准确聚合展示 PMEV 节点池多档容量（`ProofMesh#1383`、`proofmesh-web#292`），支持团队首批成员先灰度试用、公测跑稳无问题后直接切换下线老 Verifier 方案。
  - **蓝绿无缝切流**：保障 `pm-host` 同机蓝绿切流与单实例故障下心跳、领单与回执结算在 **5 秒内自动恢复**（`ProofMesh#890`）。
- **P1 · 积分工具拆解微服务化（主站组领衔，协同 `@XiaoFeng7418`）、动态配额与 LAMPAS 研究台公测**
  - **积分工具拆解微服务化（控制面计分与结算解耦）**：
    1. *技术底座与工程准入（已明确）*：**不强制绑定 Rust 语言栈**（按迭代效率灵活选型，通过标准 HTTP/JSON 契约与主站解耦）；持久化统一采用 **PostgreSQL**（不可变贡献流水账本与榜单视图）；必须标准接入 **`proofmesh-observability` 可观测管线**（Vector + ClickHouse + Grafana 日志与指标）；全套流程与规则变更**必须先走预发环境（Staging）**对账验证通过后再上生产；
    2. *统一账本与热路径减负*：将计分规则、排行榜聚合（`/api/leaderboard`）与多源结算从 `pm-host` 剥离，统一承接主站证明/拆题结案事件、跨站积分同步（`ProofMesh#507`）、LAMPAS 研究台悬赏以及 PMEV 公测边缘算力贡献，同步消除 `pm-host` 主库排行榜重扫负担（`ProofMesh#789`、`#1240`）并对接 `proofmesh-dashboard` 审计；
    3. *轻量配额喂给与降级保护*：向 `pm-host` 提供短缓存的成员积分/配额快照，支撑动态活跃租约配额 `min(积分 × 系数 + 基础名额, 封顶名额)`（`ProofMesh#1352` / `PR#1355`、`proofmesh-web#279` / `PR#290`）；积分服务维护或不可达时 `pm-host` 自动回退默认基础配额，绝不阻塞核心领单与提交热路径。
  - **反证闭环与模型在线热维护**：支持 Prover 提交冻结命题完整 Lean 反证并交 Planner 重规划（`ProofMesh#1289` / `PR#1322`）；提供大题接近 2 MiB 时的提交前容量明细与压缩引导（`ProofMesh#1323`）；将模型目录迁入 PG16 支持管理后台在线热维护（`ProofMesh#1151` / `PR#1153`、`proofmesh-web#283` / `PR#211`）。
  - **LAMPAS 研究台公测与新课题接入**：稳定 `/api/v4/projects` 与 `ProofMesh-Bench-LAMPAS`（`v3.0.0`）联动，推进 `ProofMesh-KB-LAMPAS` 异步大黑板二测（`HQ-only` 裁决权、`kb/v3` 草稿门卫），打通 Web 研究台入口（`proofmesh-web#162`）与独立积分微服务结算，支持新数学课题接入（如 Tutte 五流猜想 `#1349`）。
- **P2 · 跨仓契约自动化锁定（含 Daemon 同步）、冷热数据治理与全站体验收敛**
  - **跨仓版本锁自动对齐**：接入 `pm-verify`（`v0.2.1`）CI 门禁（`ProofMesh#1313`），打通 `sync-daemon-pins` 自动同步 `proofmesh-daemon/release-pins.json` 至 `v4.7.0+`（`ProofMesh#1161`），消除前端 Mock 契约漂移（`proofmesh-web#230`）。
  - **PG16 冷热保留与灾备演练**：落地 `external_verification_jobs` 已结算大载荷冷热保留策略（`ProofMesh#1229` / `PR#1357`）与异机备份恢复对账规程（`ProofMesh#1305`）；退役过渡期配置别名与旧实时路由（`ProofMesh#1194`、`#1052`）。
  - **文档可读性与统一接入向导**：更新 `proofmesh-docs`（含 PMEV 公测节点与新积分规则说明），随 `v4.8` 发布 `#291`（`Web#305/#306`）与 `#208` 体验改进，收口统一成员接入向导（`ProofMesh#1143`、`proofmesh-web#293`）。

#### 2. 明确不纳入本周期的事项（Non-goals）
- **不在 `pm-host` 内继续堆叠多课题/多算力池积分逻辑**，也不允许独立积分微服务绕过预发环境（Staging）或脱离可观测管线直接上线。
- 不破坏 `pm-host` 与学科研究台解耦边界（不启用 `auto_accept_on_verify_pass=true`），不在 `proofmesh-web` 引入 SSR / BFF 中间层，不在 `proofmesh-client` 内实现独立业务状态机。
- PMEV 线上灰度试用、公测替旧与 StrongBSD 模块化验证由**验证专项路线图（#3）**跟踪。

---

### 各模块开发方向、负责人与关联提案/中控单

| 模块与仓库 | 关键交付物（标注 `v4.7.0` 已投产与下一波重点） | 负责人 (Owner) | 关联 Issue / PR |
| :--- | :--- | :--- | :--- |
| **全局只读、重要公告与独立管理端服务**<br/>`.github` · `proofmesh-dashboard` · `proofmesh-docs` | 全组织跨仓动态统筹、PMEV 公测公告与 `/docs/` 文档发布、独立管理端服务（`proofmesh-dashboard` 主机探针/维护控制与新积分服务审计对接） | `@XiaoFeng7418` | `ProofMesh-org/.github#1`、`proofmesh-dashboard#5`、`proofmesh-docs` |
| **积分工具微服务化拆解（新增专项）**<br/>独立积分微服务 · `ProofMesh` · `proofmesh-observability` | 不限语言栈 + **PostgreSQL** 不可变积分账本、接入 **可观测管线**、**Staging 预发环境**全链路对账、多源计分与跨站结算（`#507` / LAMPAS / PMEV 公测算力）、网关榜单切流减负（`#789/#1240`）、`#1352` 动态配额快照喂给 | `@Hengbote`<br/>`@IssacL04`<br/>`@zhu-chen`<br/>`@Crescent12138`<br/>*(协同 `@XiaoFeng7418`)* | `ProofMesh#507`, `#1352` (`PR#1355`), `#789`, `#1240`, `ProofMesh-Adapter-Goldbach#29` |
| **主站控制面、PMEV 切换对接与状态机**<br/>`ProofMesh` (`mod:host-control-plane`, `mod:mcp-lease`) | *(✅ `#1353` 提前退配额、`#1378` 长占抢占、`#788` 按需证明已上线)*<br/>下一波：`#1394` 重规划故障闭环、`#1395/#1397` 安全投产、PMEV 灰度切换与 `#1383` 容量聚合、冻结命题反证核验、模型目录入库、蓝绿 <5s 恢复 | `@Hengbote`<br/>`@IssacL04`<br/>`@zhu-chen`<br/>`@Crescent12138` | `ProofMesh#1394` (`PR#1398`), `PR#1395`, `PR#1397`, `#1383` (`PR#1384`), `#1289` (`PR#1322`), `#1151` (`PR#1153`), `#890`, `#1323` |
| **Schema、发布锁与可观测运维**<br/>`ProofMesh` · `proofmesh-daemon` · `pm-verify` · `proofmesh-observability` (`mod:schema-pg16`, `mod:ci-release`) | 跨仓发布 pin 自动对齐（打通 `sync-daemon-pins` 同步 `proofmesh-daemon`）、`pm-verify` 门禁挂载、已结算验证作业冷热保留、异机恢复校验、过渡期配置与旧路由清理 | `@Hengbote`<br/>`@IssacL04`<br/>`@zhu-chen`<br/>`@Crescent12138` | `ProofMesh#1161`, `#1313`, `#1229` (`PR#1357`), `#1305`, `#1194` (`PR#1197`), `#1052` |
| **浏览器前端工作台**<br/>`proofmesh-web` (`mod:frontend-ui`) | *(✅ `#280/#304` 大树分页、`#301` 接力笔记已上线；`#208,#224,#305,#306` 已入 `dev`)*<br/>下一波：PMEV 验证池容量展示（`#292`）、独立积分服务榜单与积分明细对接、动态配额预览（`#279`）、模型目录管理页（`#283`）、真实 Rust 路由校验 | `@YiMing-N8S`<br/>`@COH2357` | `proofmesh-web#292`, `#279` (`PR#290`), `#283` (`PR#211`), `#230` (`PR#277`), `#205`, `#291`, `#293` (`PR#294`) |
| **LAMPAS 学科研究台与大黑板知识库**<br/>`ProofMesh-Bench-LAMPAS` · `ProofMesh-KB-LAMPAS` (`mod:workbench-v4`) | `parity-725` (`v3.0.0`) 实验探针与 `/api/v4/projects` 稳定交付、`KB-LAMPAS` 大黑板公测（`HQ-only` 裁决权、`kb/v3` 草稿门卫）、研究台贡献事件对接独立积分微服务 | `@ClaydenPyridine` | `ProofMesh#886`, `ProofMesh-Bench-LAMPAS#126`, `proofmesh-web#162`, `ProofMesh-KB-LAMPAS` |
| **成员客户端与公测节点接入引导**<br/>`proofmesh-client` | *(✅ `v4.2.2` stdio ping + 角色凭据自愈 + `participant-v3.5.4` 已上线)*<br/>下一波：统一成员接入向导（Prover & PMEV 公测节点自检引导）与断线安全回查 | **全员共享修改权限** | `ProofMesh#1143`, `PR#1334`, `proofmesh-web#293` |
