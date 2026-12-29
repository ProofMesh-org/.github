# #3 [Roadmap] 2027 Q1 验证执行面专项路线图（Baseline v4.7.0）：Verifier 加固、PMEV 线上灰度与公测及 StrongBSD 攻坚

- **链接**: https://github.com/orgs/ProofMesh-org/discussions/3
- **分类**: Roadmap (`roadmap`)
- **标签**: `repo:ProofMesh`, `repo:ProofMesh-Verifier`, `repo:ProofMesh-Edge-Verifier`, `repo:proofmesh-orchestrator`, `mod:host-control-plane`, `mod:verifier-worker`, `mod:ci-release`
- **作者**: @Crescent12138
- **创建时间**: 2026-12-29T15:39:51Z
- **最后更新**: 2026-12-29T17:42:07Z

---

### 规划周期 / 里程碑名称

**Baseline v2026.12.30（`ProofMesh v4.7.0` · `ProofMesh-Verifier ccc6082b/#114` · `participant-v3.5.4` · `PMEV dev @ e533f74b`） → 2027 Q1 验证面加固、PMEV 线上灰度实验与社区公测及 StrongBSD 攻坚规划**

---

### 核心目标与优先级排序（P0 / P1 / P2）

#### 0. 验证面双轨基线与 PMEV 战略阶段跃迁（Verification Baseline v4.7.0）
- **专项负责人（Owner）**：`@yanshiqwq`（灰度切流开关与容量接口协同主站组 `@Hengbote`、`@IssacL04`、`@zhu-chen`、`@Crescent12138`；公测算力激励对接主站独立积分微服务；灰度/公测公告与接入指南由 `@XiaoFeng7418` 统筹发布）。
- **现役生产基线（`v4.7.0` 已联合上线，作为灰度兜底基座）**：
  - `ProofMesh-Verifier`（`main @ ccc6082b` / `PR#114`）+ 双架构镜像 `participant-v3.5.4`（Lean 4.36.0）稳定承载当前线上流量；✅ `ProofMesh#1373`（`pm-lake-merge` 传递依赖闭包与并发淘汰）已正式结案；✅ 私有 overlay 增量验证冻结闭包（`Verifier PR#34`）已上线；`dev` 已就绪 Trusted 多槽并发（`PR#115`）与 Slurm FairShare 调度（`PR#116 / PR-S2`）。
- **PMEV（`ProofMesh-Edge-Verifier / pm-aegis`）战略定位升级：从「隔离内测」正式转入「线上灰度实验 → 社区公测」**：
  - **准入就绪度**：`PMEV dev @ e533f74b` 已密集完成多模块边缘闭包与中心官方内核复核（`PR#26`）、迁移 `008` 同库回滚兼容（`PR#49`）、Worker 准入与容量统计对齐（`PR#43,#45`）、影子严格有效裁决一致性门禁（`PR#37,#42,#46`）、已启动租约提交守卫与防中心复核自锁（`PR#48`）、双 Worker 原生接力（`PR#47`）及边缘 Slurm 回填 + FairShare 调度（`PR#50 / PR-S4`），**已具备启动线上灰度实验与开放公测的技术基座**。

#### 1. 下一阶段核心目标与优先级（聚焦 PMEV 线上灰度 → 社区公测闭环）
- **P0 · PMEV 线上灰度准入护栏、重规划故障闭环与秒级回退机制**
  - **G0 线上影子准入（M7 72h 严格门禁）**：基于 `PMEV#37/#42/#46` 严格有效裁决门禁与通知隔离，启动独立新 `pmev-shadow` **连续 72 小时线上真实流量旁路对账**（`divergence == 0 && lost == 0`）；同步收敛 `resource_limit` 同配额重复重派断路器与退避升档机制（`PMEV#27` / `R15`）。
  - **G1 线上分阶段灰度实验（Canary Rollout）**：协同主站在 `pm-host` 配置热切换灰度路由与**一键秒级回退开关**（遵循 D12 队列排空规程）：
    1. *第一跳（草稿池灰度 Draft Canary）*：按 `10% → 50% → 100%` 将非落盘草稿验证切流至 PMEV，实测公网边缘节点抖动、超时接管与中心裁决吞吐；
    2. *第二跳（正式 L1 轻档位灰度 Trusted Canary）*：按小比例白名单课题/流量（`5% → 25%`）灰度切入正式 L1 验证，由中心 `pmev-arbiter` 官方 Lean 内核 100% 复核签发回执，现役 `ProofMesh-Verifier` 全程热备兜底。
  - **重规划环境故障与主站容量三态闭环**：配合主站 `PR#1395`（多文件 `Contract.lean` 守卫）与 `PR#1398` 彻底消除线上重规划 `WORKER_ENV_FAULT`（`ProofMesh#1394`）；打通主站 `/api/verifiers` 与前端三态容量面板（`ProofMesh#1383`、`proofmesh-web#292`），实时呈现现役池与 PMEV 灰度/公测池水位。
- **P1 · PMEV 开放社区公测（Public Beta）、StrongBSD 实战与生产 L1 提速**
  - **G2 开放社区公测（PMEV Public Beta Launch）**：
    1. *一键接入与安全沙箱体验*：打磨 `pmev-packs-pilot` / `proofmesh-edge-pilot` 公测发行包（Linux NS 沙箱、签名 `.lcas` Lean 4.36.0 扩展包校验、自动内存预算、空闲预热、跨机断线接管与私有 R2 凭据轮换 `R02–R05`），联合 `@XiaoFeng7418` 发布公测公告与 `/docs/` 接入教程；
    2. *公测算力激励对接独立积分微服务*：将 PMEV 中心复核通过的有效边缘算力贡献事件标准化输出至主站新拆解的**独立积分与结算微服务**，形成透明可审计的社区公测算力积分激励闭环。
  - **G3 公测实战课题验收（StrongBSD T1: 9 模块 → T2: 160 模块，`R06–R27`）**：
    1. 修复 `proofmesh-orchestrator` 根证明占位与提前引用依赖阻断项，跑通站内「连续三数」单根题拆题、双人交付、局部修订回执复用与根核验闭环；
    2. 攻克 Mode-M 真实模块兼容（`@[simp]`、`def`、`import all` 与 `.olean.private` 私有侧车强制校验），依托 PMEV 公测节点池完成 **StrongBSD T1（9 模块）** 多成员协同重编与根回执签发，并按实测公测吞吐推进 **T2（第 50 层 160 累计模块）**。
  - **现役生产池调度升级与 L1 冷启动消除**：将 `ProofMesh-Verifier` `dev` 已就绪的 Trusted 多槽并发（`PR#115`）与 Slurm FairShare 调度（`PR#116`）发版上线；推进只读预热 / Mathlib 增量 Header 消除现役 L1 每单 ~3s 冷启动开销（`ProofMesh-Verifier#57`），排查高并发线程故障（`ProofMesh#763`）。
- **P2 · Phase-2 CAS 极速分发与历史兼容桥清理**
  - 面向公测节点规模扩大后的带宽优化，推进 Phase-2 CAS（OleanZ 逐模块压缩、二层冷热缓存与 1-Hop 增量分发，`PMEV#17`）；贯通 `ProofMesh-Verifier#1` 能力迁出并退役 v3.1/v3.2 旧版 Worker `draft/plan` 兼容桥接（`ProofMesh-Verifier#69`）。

#### 2. 灰度与公测刚性安全红线（Safety Guardrails & Non-goals）
- **灰度必带回退、中心必做内核复核**：灰度实验严禁关闭 `pmev-arbiter` 中心官方 Lean 内核复核与题面锁定；未通过新 `pmev-shadow` 72h 对账前不切入正式结算流量，且任意灰度阶段出现健全性分歧必须支持秒级切回现役 `ProofMesh-Verifier`。
- **绝不允许含 `sorry` 草稿桩进入正式签名扩展包、正式完成回执或正式积分结算**（`R26`）。
- 在公测完成 StrongBSD T1（9 模块）与 T2（160 模块）真实吞吐校准前，不盲目承诺全量 15,523 模块（378 层）的硬性日历截止日（`R28`）。

---

### 各模块开发方向、负责人与关联提案/中控单

| 子方向与仓库 | 关键交付物与验收标准（标注本轮已就绪进展） | 负责人 (Owner) | 关联 Issue / PR / 台账 |
| :--- | :--- | :---: | :--- |
| **PMEV 线上影子、分档灰度实验与社区公测**<br/>`ProofMesh-Edge-Verifier` · `pmev-packs-pilot` · `proofmesh-edge-pilot` · `ProofMesh` | *(✅ `#37/#42/#46` 影子严格门禁、`#45` 容量上报、`#48` 提交守卫、`#49` 迁移回滚、`#50` 边缘 FairShare 已入 `dev`)*<br/>下一波：新 `pmev-shadow` 72h 准入 → **草稿池灰度 → L1 小流量灰度（含秒级回退）** → **开放社区公测一键包发布** → 公测算力事件对接独立积分微服务 | `@yanshiqwq`<br/>*(主站灰度开关协同主站组；公测公告协同 `@XiaoFeng7418`)* | `R01–R05`, `R15`, `R31–R32`, `PMEV#27`;<br/>`ProofMesh#1383`, `proofmesh-web#292` |
| **大规模 DAG 编排与 StrongBSD 公测实战**<br/>`proofmesh-orchestrator` · `ProofMesh-Edge-Verifier` | 修复 `pm-orch` 阻断项，打通站内「连续三数」单根题全流程，补齐 Mode-M 模块语法与 `.olean.private` 侧车审计，在公测池完成 StrongBSD T1（9 模块）→ T2（160 模块）验收 | `@yanshiqwq`<br/>*(站内联调协同主站组)* | `R06–R14`, `R16–R30`;<br/>`proofmesh-orchestrator` (`a6fc65ff` / `55379f2`) |
| **现役生产验证面兜底、公平调度与提速**<br/>`ProofMesh-Verifier` · `ProofMesh` (`pm-lake-merge`) | *(✅ `#1373` 缓存闭包、`Verifier#34` 冻结闭包 overlay 已上线；`#115` 多槽、`#116` FairShare、`#1395` 多文件守卫已入 `dev`)*<br/>下一波：`#1394` 重规划环境故障闭环、FairShare 生产发版、Mathlib 增量 Header 降冷启动 | `@yanshiqwq`<br/>*(主站接口协同主站组)* | `ProofMesh#1394` (`PR#1398`), `PR#1395`, `#763`;<br/>`ProofMesh-Verifier#115`, `#116`, `#57` (`PR#111`) |
| **Phase-2 CAS 带宽演进与旧桥清理**<br/>`ProofMesh-Edge-Verifier` · `ProofMesh-Verifier` | 公测规模化 OleanZ 逐模块压缩、二层冷热缓存与 1-Hop 增量分发；现役 v3.1/3.2 Worker 旧兼容桥退役 | `@yanshiqwq` | `PMEV#17`, `ProofMesh-Verifier#1`, `#69` |
