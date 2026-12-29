# #3 [Roadmap] 2027 Q1 验证执行面专项路线图：Verifier 加固、PMEV 试点切流（M7）与 StrongBSD 攻坚

- **链接**: https://github.com/orgs/ProofMesh-org/discussions/3
- **分类**: Roadmap (`roadmap`)
- **标签**: `repo:ProofMesh`, `repo:ProofMesh-Verifier`, `repo:ProofMesh-Edge-Verifier`, `repo:proofmesh-orchestrator`, `mod:host-control-plane`, `mod:verifier-worker`, `mod:ci-release`
- **作者**: @Crescent12138
- **创建时间**: 2026-12-29T15:39:51Z
- **最后更新**: 2026-12-29T15:41:02Z

---

> 📌 **路线图双帖导览**：本帖为 **验证执行面演进专项**；主站控制面、前端大树工作台、客户端、725 研究台与全组织权限治理总纲详见 **[#2 [Roadmap] 2027 Q1 主站生态演进总纲（Baseline v4.6.1）：控制面、大树工作台、725 研究台与跨仓治理](https://github.com/orgs/ProofMesh-org/discussions/2)**。

### 规划周期 / 里程碑名称

**Baseline v2026.12（`ProofMesh-Verifier v4.2.1` · `pm-lake-merge` v2 · `PMEV worker-pilot-v0.4.0` · `R01–R32` 台账） → 2027 Q1 验证执行面与 StrongBSD 模块化验证演进规划**

---

### 核心目标与优先级排序（P0 / P1 / P2）

#### 0. 验证面双轨架构基线快照（Verification Baseline）
- **专项总负责人（Owner）**：@yanshiqwq（跨主站合并/容量接口与主站组 @Hengbote、@IssacL04、@zhu-chen、@Crescent12138 协同；里程碑重大进展与生产切流公告由 @XiaoFeng7418 统筹发布）。
- **现役生产验证基线**：`ProofMesh-Verifier v4.2.1` + `participant-v3.5.3`（Lean 4.36.0）稳定承载主站草稿池（内存 2048）、正式 L1 及五个专用重档位（`AXIOMS` / `L2` / `BUILD_L1` / `BUILD_L2` / `CERTIFICATE`）；超 2 MiB 大题由 `pm-lake-merge` 多文件增量 `.olean` 核验，`dev` 已合入 `#1387`（缓存闭包与并发修复）与冻结证明图私有 overlay 增量核验（`ProofMesh#1138` + `ProofMesh-Verifier#34`）。
- **下一代边缘验证试点基线（`ProofMesh-Edge-Verifier / pm-aegis`）**：`dev` 已完成 Linux/WSL2 崩溃零转储保护（D59）、`resource_limit` 重复重试上限（`#28`）、隔离 staging shadow 门禁（`#33`/`#35`）、排空与分槽内存预算/真实容量上报（`#39`/`#41`/`#43`）、shadow 有效裁决一致性门禁（`#37`）及 DAG 边缘闭包（`#26`）；西邮旧旁路累计 3,042 条线上正式观察 **0 明确冲突**。按 `R01–R32` 验收台账当前处于**隔离试点与旁路观察期，未完成新代理连续 72 小时对账前严禁生产切流**。

#### 1. 本周期核心目标与优先级
- **P0 · 验证健全性（Soundness）、缓存隔离与容量/回滚护栏**
  - **合并缓存与冻结图健全性投产实测**：随主站新版本投产 `#1387` 与 `#1138`/`Verifier#34`，在生产与预发实测上游依赖变动触发下游 `.olean` 缓存失效、cgroup 内存门禁与并发缓存淘汰安全，彻底结案 `ProofMesh#1373`。
  - **容量统计对齐与退避/回滚保护**：端到端对齐 Worker 准入、中心租约上限、`/v1/stats` 与主站 `/api/verifiers` 的分档容量投影，区分统计缺失、裁剪与真实零值（`PMEV#30`、`ProofMesh#1383`）；落地 `resource_limit` 中间重派与正式终态分离统计及退避升档验收（`PMEV#27` / `R15`）；解决 PMEV 迁移 `008` 后同一数据库向下退版启动兼容性（`PMEV#44`）。
- **P1 · 生产 L1 冷启动优化、PMEV Mode-M 模块兼容与 StrongBSD 批次推进**
  - **生产 Verifier 编译提速**：基于已合入 `dev` 的 opt-in Mathlib 预热 supervisor（`#104`/`#106`）与在途增量 Header 快照（`PR#111`/`#112`），消除 L1 每单 ~3s Mathlib 冷启动开销（`ProofMesh-Verifier#57`），排查高负载下 Worker 线程创建故障（`ProofMesh#763`）。
  - **三线并行汇合攻克首批真实 BSD（StrongBSD T1: 9 模块闭包，`R02–R27`）**：
    1. *站内单根题多人闭环（`R06–R10`, `R22`）*：收敛 `proofmesh-orchestrator` 高扇入（`32²=1,024`）合取树与 378 层蕴含降维导入，跑通「测试站仅发一题（连续三数）→ 普通成员提案拆题、另一人复核 → 双人各交一支 → 局部修订另一支回执复用 → 根证明核验」；
    2. *物理试点可靠性（`R02`, `R03`, `R05`）*：两台独立物理机心跳、跨成员签出、断线跨物理机接管、迟到结果 409 拦截与私有 R2 授权轮换及原编码回读；
    3. *Mode-M 真实模块级语法兼容（`R11–R14`, `R16–R21`, `R23–R24`）*：在西邮隔离实例攻克 `Flat.Dim.Accessor` 首批 9 模块所需的 `@[simp]`、`def`、`import all` 与 `.olean.private` 私有侧车核验（缺侧车、篡改定义或混装快照必拒），三线汇合完成 **StrongBSD T1（9 模块闭包）** 多成员拆分、干净重编与唯一根回执签发，再按实测吞吐推进 **T2（第 50 层 160 累计模块）**。
- **P1/P2 · M7 生产切流门禁与 Phase-2 CAS 存储演进**
  - **M7 连续 72 小时影子对账与分步切流（`R31–R32`）**：验证缺数据阻断切流（`proofmesh-orchestrator#2`）与通知隔离（防误降权历史成员），启动独立新 `pmev-shadow` **连续 72 小时真实流量对账**（强制 `divergence == 0 && lost == 0`），达标后按「先草稿池、后正式队列」及 D12 旧队列归零排空、旧单号可查与一键回退规程分步审批切流。
  - **Phase-2 CAS 与旧桥接清理（P2）**：推进 OleanZ 逐模块压缩、二层冷热缓存与 1-Hop 增量分发演进（`PMEV#17`）；退役 `ProofMesh-Verifier` 中 v3.1/v3.2 旧版 Worker `draft/plan` 兼容桥接（`ProofMesh-Verifier#69`）。

#### 2. 明确不纳入本周期的事项（Non-goals）
- **绝不跳过独立新 `pmev-shadow` 连续 72 小时零协议错误、零健全性分歧门禁提前切流生产主站**（历史旧旁路 3,042 条记录不计入新代理连续 72h 窗口）。
- **绝不允许含 `sorry` 草稿桩进入正式签名扩展包、正式完成回执或正式积分结算**（`R26`）。
- 在 T1（9 模块）与 T2（160 模块）取得至少两批不同深度的真实社区吞吐与人工修补量数据前，不盲目锁定 StrongBSD 全量 15,523 模块（378 层，T7/T8）的硬性完工日历（`R28`）。

---

### 各模块开发方向、负责人与关联提案/中控单

| 子方向与关联仓库 | 关键交付物与验收口径 | 负责人 (Owner) | 关联 Issue / PR / 台账 |
| :--- | :--- | :---: | :--- |
| **生产验证面健全性与提速**<br/>`ProofMesh-Verifier` · `ProofMesh` (`pm-lake-merge`) | `#1373`（`#1387`）缓存失效线上实测闭环、冻结证明图 overlay 增量核验（`#1138`/`Verifier#34`）、Mathlib 预热/增量 Header 降冷启动、多档共享容量对齐、退役旧 Worker 兼容桥 | @yanshiqwq<br/>*(主站接口协同主站组)* | `ProofMesh#1373` (`PR#1387`), `#1138`, `#1383` (`PR#1384`), `#763`;<br/>`ProofMesh-Verifier#34`, `#57` (`PR#104`, `#111`, `#112`), `#75`, `#69` |
| **PMEV 核心服务、沙箱与私有 R2 试点**<br/>`ProofMesh-Edge-Verifier` · `pmev-packs-pilot` · `proofmesh-edge-pilot` | 跨物理机接管、私有 R2 凭据轮换、`resource_limit` 退避升档验收、迁移 `008` 向下退版兼容、Mode-M 模块语法与 `.olean.private` 侧车审计、Phase-2 CAS 演进 | @yanshiqwq | `PMEV#30` (`PR#43`/`#45`), `#44`, `#27` (`PR#28`), `#37`, `#26`, `#17`;<br/>`R01–R05`, `R15–R21`, `R23–R24` |
| **大规模 DAG 编排与 StrongBSD 批次验收**<br/>`proofmesh-orchestrator` · `ProofMesh-Edge-Verifier` | 收敛 `pm-orch` 1,024 扇入合取树与 378 层降维导入、测试站「连续三数」单根题全链路验收、`sorry` 桩隔离与级联失效、StrongBSD T1（9 模块）→ T2（160 模块）社区签收 | @yanshiqwq<br/>*(站内联调协同主站组)* | `R06–R14`, `R22`, `R25–R30`;<br/>`proofmesh-orchestrator` (`PR#1`, `PR#2`, `PR#4`) |
| **M7 连续 72h 影子对账与生产切流**<br/>`ProofMesh-Edge-Verifier` · `proofmesh-orchestrator` · `ProofMesh` | 缺数据阻断切流、通知隔离、新 `pmev-shadow` 连续 72h 零分歧对账、D12 旧队列排空与分阶段切流演练（切流公告由 @XiaoFeng7418 协同发布） | @yanshiqwq<br/>*(公告协同 @XiaoFeng7418)* | `R31–R32`, `PMEV PR#46`, `PMEV docs/M7_SHADOW.md` |
