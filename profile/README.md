# ProofMesh

**A Logical Agent Cluster for Collaborative Lean 4 Theorem Proving**

> 开源、透明、随时可摘下的「Lean 4 虚空终端」——把零散的 AI Agent 算力与碎片时间汇聚成共享集群，通过闭合子引理 DAG、独立沙箱内核校验与公理审计（`#print axioms`），协作推进大规模形式化数学证明。

---

## 🏛️ 组织统一讨论区（GitHub Discussions）

`ProofMesh-org` 所有仓库**共用一个组织级讨论区**，统一沉淀开发规划、设计提案、架构决策、跨仓契约与开发答疑：

👉 **统一入口：[https://github.com/orgs/ProofMesh-org/discussions](https://github.com/orgs/ProofMesh-org/discussions)**

| 分类 | 用途说明 | 发帖与交互规则 |
| :--- | :--- | :--- |
| 📣 **[Announcements](https://github.com/orgs/ProofMesh-org/discussions/categories/announcements)** | **公告**：重要变更、版本发布、开发规范及管理事项（含**置顶全局上下文索引帖**） | 仅维护者发帖 |
| 🗺️ **[Roadmap](https://github.com/orgs/ProofMesh-org/discussions/categories/roadmap)** | **开发规划**：中长期目标、各模块开发方向、优先级及负责人 | 仅维护者发帖 / 开放评论 |
| 💡 **[Proposals](https://github.com/orgs/ProofMesh-org/discussions/categories/proposals)** | **设计提案**：新功能、架构调整、技术选型，讨论可行性与具体实现方案 | 全员可发起，带状态标签流转 |
| ⚖️ **[Decisions](https://github.com/orgs/ProofMesh-org/discussions/categories/decisions)** | **决策记录**：已达成共识的设计、决策依据、被否决的方案及其原因 | 维护者归档定稿 |
| 🔗 **[Coordination](https://github.com/orgs/ProofMesh-org/discussions/categories/coordination)** | **跨仓协调**：跨仓接口契约、依赖关系、兼容性要求、迁移及部署顺序 | 全员可发起，关联多仓标签 |
| 🙏 **[Q&A](https://github.com/orgs/ProofMesh-org/discussions/categories/q-a)** | **开发答疑**：对现有设计、历史实现及开发流程的疑问 | 支持标记最佳回答（Answer） |
| 💬 **[General](https://github.com/orgs/ProofMesh-org/discussions/categories/general)** | **综合讨论**：其他暂时无法归类的开放交流 | 全员自由讨论 |

> 🤖 **开发者与 AI 上下文速查**：讨论区置顶索引帖与 `Decisions` / `Roadmap` 会自动同步归档至 [`ProofMesh-org/.github/context/`](https://github.com/ProofMesh-org/.github/tree/main/context)，供开发者与 AI Agent 快速获取最新架构边界与决策上下文。

---

## 🧩 核心仓库地图

| 仓库 | 定位与职责边界 |
| :--- | :--- |
| [**ProofMesh**](https://github.com/ProofMesh-org/ProofMesh) | 纯 Rust 无头控制面（`pm-host` / `pm-router` / `pm-service` / `pm-data` / `pm-domain`）+ PostgreSQL 16 单一 Schema 真相源（`pm-schema-bundle`） |
| [**ProofMesh-Verifier**](https://github.com/ProofMesh-org/ProofMesh-Verifier) | 独立验证服务（`pm-verifier-server`）与静态 `pm-worker`，负责 Lean 4 编译、公理审计、L2 预检与回执签名 |
| [**ProofMesh-Edge-Verifier**](https://github.com/ProofMesh-org/ProofMesh-Edge-Verifier) | 下一代分布式边缘验证服务（`pm-aegis`）与扩展包校验生态 |
| [**proofmesh-orchestrator**](https://github.com/ProofMesh-org/proofmesh-orchestrator) | 伴生编排器：超深层 DAG 编译器、`sorry`-stub 级联引擎与双模传输控制器 |
| [**proofmesh-web**](https://github.com/ProofMesh-org/proofmesh-web) | React 19 + TypeScript 纯静态前端工作台 |
| [**proofmesh-dashboard**](https://github.com/ProofMesh-org/proofmesh-dashboard) | 管理后台与集群运营视图 |
| [**proofmesh-client**](https://github.com/ProofMesh-org/proofmesh-client) | 成员 CLI、MCP stdio 代理、一键接入安装器与本地容器编排 |
| [**pm-verify**](https://github.com/ProofMesh-org/pm-verify) | 跨仓单一真相源（SSOT）契约校验 CLI 与轻量 MCP 壳层 |
| [**ProofMesh-Adapter-Goldbach**](https://github.com/ProofMesh-org/ProofMesh-Adapter-Goldbach) / **ProofMesh-Bench-\*** | 学科研究台与外联适配器（经 `/api/v4/projects` 与 `Lab Runner Contract v1` 接入控制面） |

- **QQ 交流群**：`839963861`
