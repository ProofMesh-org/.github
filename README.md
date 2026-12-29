# ProofMesh-org/.github — 组织级讨论区与治理上下文中枢

本仓库是 `ProofMesh-org` 组织的社区治理与跨仓上下文承载源仓库（Source Repository），承担三项职责：

1. **统一承载 [ProofMesh 组织级 GitHub Discussions](https://github.com/orgs/ProofMesh-org/discussions)**（全组织各仓库共用同一讨论区）；
2. **托管全组织共享的 Discussion / Issue 引导模板与标签体系**（`.github/DISCUSSION_TEMPLATE/`、`.github/ISSUE_TEMPLATE/config.yml`）；
3. **自动同步置顶上下文索引与架构决策快照**（[`context/`](./context)），便于人类开发者和 AI Coding Agent 零门槛获取最新全局上下文。

---

## 一、讨论区分类规范（7 大分类）

| 分类 | 版式（Format） | 适用范围 |
| :--- | :--- | :--- |
| **Announcements（公告）** | Announcement（仅维护者发帖） | 重要变更、版本发布、开发规范及管理事项；承载**全局置顶上下文索引帖** |
| **Roadmap（开发规划）** | Announcement（仅维护者发帖） | 中长期目标、各模块开发方向、优先级及负责人 |
| **Proposals（设计提案）** | Open-ended discussion | 新功能、架构调整、技术选型等，讨论可行性与具体实现方案 |
| **Decisions（决策记录）** | Announcement（维护者归档） | 记录已经达成共识的设计、决策依据、被否决的方案及其原因（ADR） |
| **Coordination（跨仓协调）** | Open-ended discussion | 跨仓接口契约、依赖关系、兼容性要求、迁移及部署顺序 |
| **Q&A（开发答疑）** | Question & Answer（支持最佳回答） | 对现有设计、历史实现及开发流程的疑问，解决后请标记 `Mark as answer` |
| **General（综合讨论）** | Open-ended discussion | 其他暂时无法归类的讨论 |

---

## 二、标签体系（仓库 · 模块 · 提案状态）

通过三组前缀化标签对讨论帖进行正交标记与检索：

1. **提案状态（`status:*`，互斥单选）**
   - `status:讨论中`：提案正在征集意见与方案收敛（`Proposals` 模板发帖默认自动附加）
   - `status:已采纳`：已达成共识并采纳，进入决策归档或拆解实施
   - `status:已否决`：经评估决定不予采用（需在原帖或决策记录中留存否决原因）
   - `status:已搁置`：暂缓推进，留待前置条件成熟后重评
   - `status:已废弃`：历史方案或旧决策已被新决策替代
2. **涉及仓库（`repo:*`，可多选）**
   - `repo:ProofMesh`、`repo:ProofMesh-Verifier`、`repo:ProofMesh-Edge-Verifier`、`repo:proofmesh-orchestrator`、`repo:proofmesh-web`、`repo:proofmesh-dashboard`、`repo:proofmesh-client`、`repo:proofmesh-daemon`、`repo:pm-verify`、`repo:ProofMesh-Adapter-Goldbach`、`repo:ProofMesh-Bench`
3. **涉及模块（`mod:*`，可多选）**
   - `mod:host-control-plane`、`mod:schema-pg16`、`mod:verifier-worker`、`mod:mcp-lease`、`mod:workbench-v4`、`mod:frontend-ui`、`mod:ci-release`

---

## 三、从提案到落地的协作流转规范

```text
Proposals (status:讨论中)
   │  充分讨论可行性、边界与备选方案
   ▼
达成共识 ──► 1. 发起人/维护者回填原帖顶部的「📌 最终结论」并更新状态标签（如 status:已采纳 / status:已否决）
         ──► 2. 涉及跨仓契约或架构边界时，在 Decisions 分类建立正式决策记录（ADR），与原 Proposal 互链
         ──► 3. 具体开发任务拆分为各目标仓库的 Issue（见下方跨仓拆单技巧），PR / Issue / Discussion 互相引用
         ──► 4. 重大规划、有效决策或重点提案变更时，同步更新置顶的「全局上下文索引帖」
```

### 💡 跨仓创建关联 Issue 的原生快捷操作
在某条定稿结论**评论（Comment）**右上角点击 **`...` → `Reference in new issue`**，在弹窗的 `Repository` 下拉框中选择 `ProofMesh-org` 下的目标代码仓库（如 `ProofMesh`、`ProofMesh-Verifier`、`proofmesh-web` 等），即可直接在该业务仓建单并自动生成双向引用回链。

---

## 四、开发者与 AI 快速获取项目上下文指南

为了让开发者与 AI 编程助手（Claude Code / Cursor / Antigravity / Copilot 等）无需翻阅海量历史记录即可掌握全局状态，我们提供两种同步读取通道：

### 通道 1：直接读取自动同步的 Markdown 镜像（推荐本地 / AI 读取）
本仓通过 `.github/workflows/sync-context.yml` 监听讨论区变更，自动将置顶索引帖、`Roadmap`、`Decisions` 及活跃 `Proposals` 同步至 [`context/`](./context) 目录：
- 全局自动汇总索引：[`context/INDEX.md`](./context/INDEX.md)
- 架构决策归档：[`context/decisions/`](./context/decisions/)
- 开发规划归档：[`context/roadmap/`](./context/roadmap/)

### 通道 2：通过 GitHub CLI (`gh`) 实时查询线上 Discussions
已登录 `gh` 的终端或 AI Agent 可直接执行以下命令拉取最新置顶帖与决策列表：

```bash
# 1. 拉取组织讨论区当前全局置顶帖（含全局上下文索引帖全文）
gh api graphql -f query='
{
  repository(owner: "ProofMesh-org", name: ".github") {
    pinnedDiscussions(first: 4) {
      nodes {
        discussion { number title url updatedAt body }
      }
    }
  }
}'

# 2. 按标签筛选正在「讨论中」的设计提案
gh api graphql -f query='
{
  search(query: "repo:ProofMesh-org/.github label:\"status:讨论中\"", type: DISCUSSION, first: 20) {
    nodes {
      ... on Discussion {
        number title url category { name }
        labels(first: 10) { nodes { name } }
      }
    }
  }
}'
```
