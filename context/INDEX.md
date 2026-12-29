# ProofMesh 全局讨论区上下文自动快照（AI & 开发者速查）

> 本文件由 `.github/workflows/sync-context.yml` 自动从 [ProofMesh 组织级 Discussions](https://github.com/orgs/ProofMesh-org/discussions) 同步生成，请勿手工直接修改。

## 📌 全局置顶帖（Pinned Discussions）

- **[#1 📌 ProofMesh 全局上下文索引：开发规划、有效架构决策与活跃提案](https://github.com/orgs/ProofMesh-org/discussions/1)** — 分类: `Announcements` · 更新于 `2026-12-29T17:23:15Z`

## 🗺️ 开发规划（Roadmap）

- **[#3 [Roadmap] 2027 Q1 验证执行面专项路线图（Baseline v4.7.0）：Verifier 加固、PMEV 试点切流（M7）与 StrongBSD 攻坚](https://github.com/orgs/ProofMesh-org/discussions/3)** ([本地归档](./roadmap/ROADMAP-0003.md)) — `repo:ProofMesh`, `repo:ProofMesh-Verifier`, `repo:ProofMesh-Edge-Verifier`, `repo:proofmesh-orchestrator`, `mod:host-control-plane`, `mod:verifier-worker`, `mod:ci-release`
- **[#2 [Roadmap] 2027 Q1 主站生态演进总纲（Baseline v4.7.0）：控制面、大树工作台、725 研究台与跨仓治理](https://github.com/orgs/ProofMesh-org/discussions/2)** ([本地归档](./roadmap/ROADMAP-0002.md)) — `repo:ProofMesh`, `repo:proofmesh-web`, `repo:proofmesh-dashboard`, `repo:proofmesh-client`, `repo:proofmesh-daemon`, `repo:pm-verify`, `repo:ProofMesh-Adapter-Goldbach`, `repo:ProofMesh-Bench`, `mod:host-control-plane`, `mod:schema-pg16`, `mod:mcp-lease`, `mod:workbench-v4`, `mod:frontend-ui`, `mod:ci-release`

## ⚖️ 现行有效架构决策（Active Decisions）

- *(暂无独立 Decisions 归档帖，既有架构边界详见全局索引帖正文)*

## 💡 进行中的设计提案（Active Proposals）

- *(当前无讨论中的提案)*

## 🔗 跨仓协调（Cross-Repo Coordination）

- *(当前无活跃跨仓协调帖)*

---

## 📖 主索引帖全文镜像（#1 📌 ProofMesh 全局上下文索引：开发规划、有效架构决策与活跃提案）

> 原帖地址：https://github.com/orgs/ProofMesh-org/discussions/1 （最后更新：`2026-12-29T17:23:15Z`）

> **本帖为 ProofMesh 组织级全局上下文索引（持续更新，当前生产基线：`ProofMesh v4.7.0` / `proofmesh-client v4.2.2` / `participant-v3.5.4`）**，旨在帮助人类开发者与 AI 编程助手快速掌握当前开发规划、现行刚性架构决策以及进行中的重大跨仓事项。
> - 🤖 **本地 / AI 镜像文件**：本帖与 `Decisions`、`Roadmap` 分类内容会自动同步至 [`ProofMesh-org/.github/context/INDEX.md`](https://github.com/ProofMesh-org/.github/blob/main/context/INDEX.md)。

---

## 一、当前开发规划与优先级主线（Roadmap · Baseline v4.7.0）

> 详细周期规划与模块 Owner 责任基线已按双轨发布于 **[Roadmap（开发规划）](https://github.com/orgs/ProofMesh-org/discussions/categories/roadmap)** 分类（并自动镜像至 `context/roadmap/`）：
> - 🗺️ **[#2 [Roadmap] 2027 Q1 主站生态演进总纲（Baseline v4.7.0）：控制面、大树工作台、725 研究台与跨仓治理](https://github.com/orgs/ProofMesh-org/discussions/2)**
> - 🛡️ **[#3 [Roadmap] 2027 Q1 验证执行面专项路线图（Baseline v4.7.0）：Verifier 加固、PMEV 试点切流（M7）与 StrongBSD 攻坚](https://github.com/orgs/ProofMesh-org/discussions/3)**

| 优先级 / 领域 | 核心方向（`v4.7.0` 已投产核销 `#1373/#1351/#1353/#788` 后的下一波重点） | 涉及仓库与模块 | 负责人 (Owner) | 当前重点事项参考 |
| :--- | :--- | :--- | :--- | :--- |
| **P0 · 验证健全性、公平调度与切流护栏** | 多文件 `Contract.lean` 守卫与重规划故障闭环、多档验证池共享容量聚合、Slurm FairShare 公平调度投产、PMEV 二阶段试点与连续 72h M7 影子对账 | `ProofMesh` · `ProofMesh-Verifier` · `ProofMesh-Edge-Verifier` · `proofmesh-orchestrator` (`mod:verifier-worker`) | @yanshiqwq | 重规划 `WORKER_ENV_FAULT` 闭环（`ProofMesh#1394`/`PR#1398`）、多文件守卫（`PR#1395`）、多档容量主站聚合（`#1383`、`Web#292`）、FairShare 调度（`Verifier#116`、`PMEV#50`）、StrongBSD T1 9 模块验收 |
| **P1 · 研究台规模化公测与控制面状态机** | 稳定 `/api/v4/projects` 与 `Lab Runner Contract v1`，推进 725 独立大黑板 10–50 人二测；在 `#1353`/`#1378` 上线基础上落地动态积分配额与冻结命题反证 | `ProofMesh` · `ProofMesh-Bench-725` · `ProofMesh-KB-725-1227` · `ProofMesh-Adapter-Goldbach` (`mod:workbench-v4`) | 725: @ClaydenPyridine<br/>主站: @Hengbote @IssacL04 @zhu-chen @Crescent12138 | 动态积分租约配额（`ProofMesh#1352`）、冻结命题 Lean 反证核验（`#1289`）、725 大黑板二测（`Bench-725#126`、`KB-725-1227`）、蓝绿 <5s 恢复（`#890`） |
| **P1 · 前端工作台与在线运营体验** | 在 8,000+ 节点大树分页（`#1351`）与按需证明（`#788`）投产基础上，落地模型目录入库在线热维护、验证池三态容量、管理端与 `429 Retry-After` 交互收敛 | `ProofMesh` · `proofmesh-web` (`mod:frontend-ui`, `mod:mcp-lease`) | 前端: @YiMing-N8S @COH2357<br/>主站: @Hengbote @IssacL04 @zhu-chen @Crescent12138 | 模型目录入库在线管理（`ProofMesh#1151`、`Web#283`）、剩余热读瘦身（`#789`、`#1240`）、交互与后台列表优化（`Web#291` `PR#305/#306`）、统一接入引导（`#1143`/`Web#293`） |
| **P2 · 全局公告治理、管理端服务与跨仓契约** | 全局可读与重要公告发布、独立管理端服务演进、打通 `sync-daemon-pins` 自动对齐跨仓版本 pin、建立验证作业 PG16 冷热保留边界（`proofmesh-client` 全员共享修改权限） | `.github` · `proofmesh-dashboard` · `proofmesh-docs` · `ProofMesh` · `proofmesh-client` · `proofmesh-daemon` · `pm-verify` (`mod:ci-release`, `mod:schema-pg16`) | 公告/管理端: @XiaoFeng7418<br/>主站/CI: @Hengbote @IssacL04 @zhu-chen @Crescent12138 | 发布候选与 Daemon 自动对齐（`ProofMesh#1161`）、`pm-verify` 门禁（`#1313`）、验证作业冷热保留（`#1229`）、过渡期配置退役（`#1194`）、管理端主机与计费探针 |

---

## 二、现行有效架构决策基线（Active Architectural Decisions）

> 新增或修订跨仓架构决策请在 **[Decisions（决策记录）](https://github.com/orgs/ProofMesh-org/discussions/categories/decisions)** 分类归档；被替代的旧决策标记 `status:已废弃` 并指向新决策。以下为截至目前全组织必须遵守的刚性架构基线（源自 `ProofMesh/docs/SYSTEM_ARCHITECTURE.md`）：

1. **纯 Rust 唯一控制面（`pm-host`）**
   - Python 控制面（原 `server.py` / `service.py`）已随 `ProofMesh#387` 彻底退役；全系统仅保留 `rust/crates/pm-host` 单一入站控制面与写入路径，未启用路由直接返回明确 404 错误码，不保留隐式兼容转发上游。
2. **Rust 物理四层单向依赖门禁**
   - 严格遵循 `pm-domain ← pm-data ← pm-service ← pm-router`（由 `pm-host` 唯一装配，`pm-bench` 保持纯 HTTP 黑盒隔离）；任何新增 crate 必须登记至 `check-rust-layers` 并通过 `--self-test`，严禁反向依赖或跨层直连驱动。
3. **单一 PostgreSQL 16 Schema 真相源与迁移规程**
   - 全系统 DDL 与有序迁移唯一归属 `ProofMesh` 仓 `proofmesh/schema/sql/manifest.json` + `pm-schema-bundle`，编译期内嵌并由 `pm-host --migrate` 单事务执行；全 Workspace 仅允许 `sqlx = "0.8"`，严禁引入第二套 DB 驱动或平行连接池。
   - **删列/改列铁律**：先改 Rust 读路径 → 通过 `ci-rust.yml` PG16 契约测试 → 再追加新迁移删列；严禁篡改已发布历史迁移。
4. **控制面与验证执行面物理分离**
   - 内置验证队列与旧表已整体退役（迁移 `0026`），统一经 `external_verification_jobs` 派发至独立仓 **`ProofMesh-Verifier`**（`pm-verifier-server` + `pm-worker`）及 **`ProofMesh-Edge-Verifier`**（`pm-aegis`）；验证服务不直连 PM 数据库。
5. **学科研究台解耦边界**
   - 学科领域逻辑与专属存储驻留独立研究台仓库（`ProofMesh-Adapter-Goldbach`、`ProofMesh-Bench-*` 等），仅通过 `/api/v4/projects` 与 `Lab Runner Contract v1` 与主控面交互，不进入 `pm-host` 热路径。
6. **前端纯静态与客户端薄代理边界**
   - `proofmesh-web` / `proofmesh-dashboard` 构建为纯静态产物（无 BFF/SSR，不持有会话真相）；`proofmesh-client` 仅负责 CLI、MCP stdio 代理与容器编排，不自行实现业务状态机或绕过 `/mcp`。
7. **分支与发布门禁**
   - 日常开发与 PR 统一指向 `dev` 分支，`main` 仅接收里程碑验收合并（并在发版后以 `--merge` 回流 `dev` 保持祖先链）；参与者基础镜像唯一发布通道为 `participant-v3.yml`（当前稳定浮动别名 `:participant-v3` 指向 `participant-v3.5.4`）。

---

## 三、进行中的重大提案与跨仓协调（Active Proposals & Coordinations）

> 按标签实时检索：
> - 🟡 **[所有讨论中的提案 (`status:讨论中`)](https://github.com/orgs/ProofMesh-org/discussions?discussions_q=label%3A%22status%3A%E8%AE%A8%E8%AE%BA%E4%B8%AD%22)**
> - 🟢 **[已采纳提案与决策 (`status:已采纳`)](https://github.com/orgs/ProofMesh-org/discussions?discussions_q=label%3A%22status%3A%E5%B7%B2%E9%87%87%E7%BA%B3%22)**
> - 🔗 **[跨仓协调事项 (`Coordination`)](https://github.com/orgs/ProofMesh-org/discussions/categories/coordination)**

*(新发起的重大 Proposal 与跨仓 Coordination 定立后将持续汇总于此列表)*

---

## 四、协作闭环与 AI 快速读取指引

1. **发起提案**：在 `Proposals` 分类使用表单创建（默认附带 `status:讨论中` 标签），维护者补充 `repo:*` 与 `mod:*` 标签。
2. **收敛定稿**：达成共识后，由发起人或维护者编辑原帖顶部 **「📌 最终结论」**，更新状态标签（`status:已采纳` / `status:已否决` / `status:已搁置`），涉及架构与跨仓契约时在 `Decisions` 建立正式记录。
3. **拆解落地**：在结论评论右上角点 `... → Reference in new issue` 选择目标代码仓库拆解开发 Issue，保持 Discussion ↔ Issue ↔ PR 双向互链。
4. **AI Agent 获取上下文**：
   - 直接读取自动同步文件：`ProofMesh-org/.github` 仓库下的 [`context/INDEX.md`](https://github.com/ProofMesh-org/.github/blob/main/context/INDEX.md) 与 `context/decisions/`；
   - 或使用 `gh` CLI 拉取本帖最新正文：
     ```bash
     gh api graphql -f query='{ repository(owner:"ProofMesh-org", name:".github") { discussion(number:1) { title updatedAt body } } }'
     ```
