# #2 [Roadmap] 2027 Q1 主站生态演进总纲（Baseline v4.6.1）：控制面、大树工作台、725 研究台与跨仓治理

- **链接**: https://github.com/orgs/ProofMesh-org/discussions/2
- **分类**: Roadmap (`roadmap`)
- **标签**: `repo:ProofMesh`, `repo:proofmesh-web`, `repo:proofmesh-dashboard`, `repo:proofmesh-client`, `repo:proofmesh-daemon`, `repo:pm-verify`, `repo:ProofMesh-Adapter-Goldbach`, `repo:ProofMesh-Bench`, `mod:host-control-plane`, `mod:schema-pg16`, `mod:mcp-lease`, `mod:workbench-v4`, `mod:frontend-ui`, `mod:ci-release`
- **作者**: @Crescent12138
- **创建时间**: 2026-12-29T15:39:48Z
- **最后更新**: 2026-12-29T15:40:46Z

---

> 📌 **路线图双帖导览**：本帖为 **主站生态演进总纲**；验证器内核、PMEV 二阶段试点、M7 切流与 StrongBSD 模块攻坚详见配套专项帖 **[#3 [Roadmap] 2027 Q1 验证执行面专项路线图：Verifier 加固、PMEV 试点切流（M7）与 StrongBSD 攻坚](https://github.com/orgs/ProofMesh-org/discussions/3)**。

### 规划周期 / 里程碑名称

**Baseline v2026.12（`ProofMesh v4.6.1` · PG16 Migration `0047` · `proofmesh-client v4.2.1`） → 2027 Q1 主站控制面、工作台生态与学科研究台演进规划**

---

### 核心目标与优先级排序（P0 / P1 / P2）

#### 0. 整体架构基线与跨仓治理权责（Architecture & Ownership Baseline）

截至 2026-12-29，ProofMesh 已完成从早期 Python 单体黑板向 **纯 Rust 微内核控制面（`pm-host`）+ 物理隔离多层验证面 + 契约化可插拔学科研究台** 的演进：
- **生产运行基线**：主站正式运行 `ProofMesh v4.6.1`（`pm-domain ← pm-data ← pm-service ← pm-router` 四层单向依赖，单一 PostgreSQL 16 Schema 迁移至 `0047`），配套 `ProofMesh-Verifier v4.2.1`（`participant-v3.5.3` / Lean 4.36.0）、`proofmesh-web` 纯静态工作台、`proofmesh-docs`（`/docs/`）、`proofmesh-client v4.2.1`、`proofmesh-dashboard` 独立管理端服务与 `proofmesh-observability`（Vector + ClickHouse + Grafana 零 Prometheus 观测栈）；单文件（≤2 MiB）静态拼装、超 2 MiB `pm-lake-merge` 多文件合并、原生无租约重规划胶水核验及 `/api/v4/projects` + `Lab Runner Contract v1` 均已上线。
- **跨仓责任与权限基线（Ownership Matrix）**：
  - **全局项目只读、重要公告发布与独立管理端服务**：@XiaoFeng7418（拥有全组织公/私有仓 Global Read 视野，负责 `.github` 重要公告与全局索引维护、`proofmesh-docs` 文档站及独立管理端服务 `proofmesh-dashboard`）；
  - **PM 主站控制面、数据底座与主站部署**：@Hengbote、@IssacL04、@zhu-chen、@Crescent12138（负责 `ProofMesh`、`proofmesh-daemon`、`pm-verify`、`proofmesh-observability`）；
  - **验证执行面（生产 Verifier & 下一代边缘验证 PMEV）**：@yanshiqwq（详见验证执行面专项路线图）；
  - **浏览器前端工作台**：@YiMing-N8S、@COH2357（负责 `proofmesh-web`）；
  - **725 学科研究台与大黑板科研知识库**：@ClaydenPyridine（负责 `ProofMesh-Bench-725`、`ProofMesh-KB-725-1227`）；
  - **成员客户端与本地 MCP 代理（`proofmesh-client`）**：**全员共享修改权限**（严守 Python 3.11+ 零三方依赖薄代理边界，协议与模板变更须通过 `pm-verify` 契约校验并同步主站 `release.json` pin）。

#### 1. 本周期核心目标与优先级
- **P0 · 主站高可用、发布连续性与验证容量边界对齐**
  - 保障 `pm-host` 同机蓝绿双槽原子切流与单实例故障下心跳、领单和结果上报在 **5 秒内无感恢复**（`ProofMesh#890`）。
  - 联合验证面统一 `/api/verifiers` 多档位共享容量与 PMEV 容量裁剪/未知态投影，前端准确区分运行数、有效上限与可接容量（`ProofMesh#1383`、`proofmesh-web#292`）。
- **P1 · 超大证明树协同、租约周转效率与 725 大黑板公测**
  - **超大证明树与热读减负**：投产并验收 8,000+ 节点证明树服务端分页、全树检索与深链定位（`ProofMesh#1351`、`proofmesh-web#280`，已进 `dev` 待随 `v4.7.0` 正式投产）及任务详情默认按需加载完整证明（`ProofMesh#788`/`#1389` + `proofmesh-web#300`）；继续消除 `/api/cluster/live` 与贡献榜大列全量扫描及历史会话重复遍历（`ProofMesh#789`、`#1240`）。
  - **租约周转、抢占与反证/分档闭环**：投产验收正式证明受理后提前归还个人租约名额（`ProofMesh#1353`）与长期占据节点两阶段合规抢占（`ProofMesh#1004`）；推进按 `min(积分 × 系数 + 基础名额, 封顶名额)` 动态计算活跃租约配额（`ProofMesh#1352`、`proofmesh-web#279`）；落地冻结命题完整 Lean 反证核验并衔接 Planner 重规划（`ProofMesh#1289`）；将模型分档目录迁入 PG16 支持管理后台在线热维护（`ProofMesh#1151`、`proofmesh-web#207`/`#283`）。
  - **725 研究台与 10–50 人大黑板二测**：基于已解耦的 `ProofMesh-Bench-725`（单写者网关 + 15 个 MCP 工具 + 扩展插件接口）与 `ProofMesh-KB-725-1227`（`BLACKBOARD.md` + `kb/v3` 草稿门卫 + 工具注册表）推进大规模异步公测（`ProofMesh-Bench-725#126`），并在 Web 侧打通研究台工作流入口（`proofmesh-web#162`）。
- **P2 · 跨仓契约自动化锁定、冷热数据治理与全站体验收敛**
  - 挂载 `pm-verify` 跨仓契约与源码零漂移门禁（`ProofMesh#1313`），自动化对齐 Engine / Client / Verifier / Daemon 发布候选 pin（`ProofMesh#1161`），用真实 Rust 路由消除前端 Mock 契约漂移（`proofmesh-web#230`）。
  - 建立 `external_verification_jobs` 已结算大载荷的 PG16 冷热保留与归档裁剪边界及异机备份恢复对账规程（`ProofMesh#1229`、`#1305`）；退役 Python→Rust 过渡期配置别名与历史遗留实时路由（`ProofMesh#1194`、`#1052`）。
  - 演进 `proofmesh-dashboard` 独立管理端服务的多人身份审计能力，统一打磨 `proofmesh-docs` 与 Web 28 项 UX 可用性整改及接入向导（`proofmesh-web#205`、`#291`、`#293`）。

#### 2. 明确不纳入本周期的事项（Non-goals）
- 不破坏控制面与学科研究台解耦边界：不在 `pm-host` 热路径内置特定课题计算逻辑，不开放 `auto_accept_on_verify_pass=true` 绕过人工学术复核。
- 不在 `proofmesh-web` 引入 SSR / BFF 中间层，不在 `proofmesh-client` 实现独立业务状态机，不将 P2P 实验网络（`MRN`）并入主站生产控制面。
- 验证执行器内核演进、PMEV 二阶段试点、M7 连续 72h 影子对账切流与 StrongBSD 模块级攻坚由**验证执行面专项路线图**独立跟踪。

---

### 各模块开发方向、负责人与关联提案/中控单

| 模块与关联仓库 | 关键交付物与验收重点 | 负责人 (Owner) | 关联 Issue / PR / 台账 |
| :--- | :--- | :--- | :--- |
| **全局只读、重要公告与独立管理端服务**<br/>`.github` · `proofmesh-dashboard` · `proofmesh-docs` | 全组织动态跟踪与重要公告发布、`context/INDEX.md` 全局上下文维护、独立管理端服务（`proofmesh-dashboard` 主机探针/消费导出/维护控制与多人审计演进）、主站 `/docs/` 同步 | @XiaoFeng7418 | `ProofMesh-org/.github#1`、`proofmesh-dashboard`、`proofmesh-docs`、`ProofMesh#1390` |
| **主站控制面、租约与状态机**<br/>`ProofMesh` (`mod:host-control-plane`, `mod:mcp-lease`) | 证明树服务端分页、受理后提前释放租约名额、两阶段租约抢占、动态积分配额、冻结命题 Lean 反证核验、模型目录入库热维护、热读接口瘦身、蓝绿 <5s 恢复 | @Hengbote<br/>@IssacL04<br/>@zhu-chen<br/>@Crescent12138 | `ProofMesh#1351`, `#1353`, `#1004`, `#1352` (`PR#1355`), `#1289` (`PR#1322`), `#1151` (`PR#1153`), `#788` (`PR#1389`), `#789`, `#1240`, `#890`, `#1323` |
| **Schema、发布锁与可观测运维**<br/>`ProofMesh` · `proofmesh-daemon` · `pm-verify` · `proofmesh-observability` (`mod:schema-pg16`, `mod:ci-release`) | 跨仓发布 pin 自动对齐（含 Daemon 同步）、`pm-verify` 门禁接入、已结算验证作业 PG16 冷热保留、异机恢复校验、过渡期配置别名与旧路由收口 | @Hengbote<br/>@IssacL04<br/>@zhu-chen<br/>@Crescent12138 | `ProofMesh#1161`, `#1313`, `#1229` (`PR#1357`), `#1305`, `#1194` (`PR#1197`), `#1052` |
| **浏览器前端工作台**<br/>`proofmesh-web` (`mod:frontend-ui`) | 8,000+ 节点证明树分页与深链、按需请求完整证明（`include_proofs=1`）、接力与笔记历史分页、模型目录管理页、动态配额预览、验证池三态容量展示、真实 Rust 路由契约对齐与 28 项 UX 整改 | @YiMing-N8S<br/>@COH2357 | `ProofMesh#1351` (`proofmesh-web#280`/`#298`/`#299`), `#300`, `#302`, `#296`, `#292`, `#283` (`PR#211`), `#279`, `#230` (`PR#277`), `#205`, `#291`, `#293` (`PR#294`) |
| **725 学科研究台与大黑板知识库**<br/>`ProofMesh-Bench-725` · `ProofMesh-KB-725-1227` (`mod:workbench-v4`) | `parity-725` 探针与 `/api/v4/projects` 稳定交付、外部知识大仓解耦与单写者网关、`KB-725-1227` 10–50 人异步大黑板二测（`kb/v3` 草稿门卫与工具注册表）、前端研究台联动 | @ClaydenPyridine | `ProofMesh#886`, `ProofMesh-Bench-725#126` (`PR#121`/`#123`/`#124`), `proofmesh-web#162`, `ProofMesh-KB-725-1227` |
| **成员客户端与容器安装器**<br/>`proofmesh-client` | 登录角色凭据自愈、`stdio` 空闲 MCP ping 保活不续租、Researcher 并入 Prover 安装流、参与者镜像 `:participant-v3` 自动升级守卫与双锁 BOM 校验 | **全员共享修改权限** | `proofmesh-client#129`, `#126`, `#119`, `#127`, `#125`, `ProofMesh#1143`, `PR#1334` |
