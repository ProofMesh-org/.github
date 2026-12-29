# #3 [Roadmap] 2027 Q1 验证执行面专项路线图（Baseline v4.7.0）：Verifier 加固、PMEV 试点切流（M7）与 StrongBSD 攻坚

- **链接**: https://github.com/orgs/ProofMesh-org/discussions/3
- **分类**: Roadmap (`roadmap`)
- **标签**: `repo:ProofMesh`, `repo:ProofMesh-Verifier`, `repo:ProofMesh-Edge-Verifier`, `repo:proofmesh-orchestrator`, `mod:host-control-plane`, `mod:verifier-worker`, `mod:ci-release`
- **作者**: @Crescent12138
- **创建时间**: 2026-12-29T15:39:51Z
- **最后更新**: 2026-12-29T17:23:13Z

---

### 规划周期 / 里程碑名称

**Baseline v2026.12.30（`ProofMesh v4.7.0` · `ProofMesh-Verifier ccc6082b/#114` · `participant-v3.5.4` · `PMEV dev @ e533f74b` · `R01–R32` 台账） → 2027 Q1 验证执行面与 StrongBSD 模块化验证演进规划**

---

### 核心目标与优先级排序（P0 / P1 / P2）

#### 0. 验证面双轨基线快照与本轮最新进展（Verification Baseline v4.7.0）
- **专项负责人（Owner）**：`@yanshiqwq`（跨主站合并/容量接口与 `@Hengbote`、`@IssacL04`、`@zhu-chen`、`@Crescent12138` 协同；里程碑重大进展与切流公告由 `@XiaoFeng7418` 统筹发布）。
- **现役生产基线（`v4.7.0` 已联合上线）**：
  - `ProofMesh-Verifier`（`main @ ccc6082b` / `PR#114`）+ 双架构镜像 `participant-v3.5.4`（Lean 4.36.0）承载主站全部草稿池（内存 2048）、正式 L1 及五个重档位。
  - **已上线核销项**：✅ **`ProofMesh#1373`（`PR#1387`）已正式结案**（修复 `pm-lake-merge` 传递依赖闭包与并发缓存淘汰安全）；✅ **私有 overlay 增量验证冻结 Lean 闭包**（`Verifier PR#34`）与只读预热基座/准入加固（`#57/#104/#75`）已随 `#114` 投产；✅ 生产 Verifier `dev` 已合入 Trusted 多槽协商并发（`PR#115`）及 **Slurm 多因子年龄 + FairShare 公平调度与 Trusted 水位预留**（`PR#116 / PR-S2`）。
- **下一代边缘试点基线（`ProofMesh-Edge-Verifier / pm-aegis`，`dev @ e533f74b`）**：
  - **`dev` 最新突破**：✅ 迁移 `008` 同库回滚启动兼容已修复（`PMEV#44` / `PR#49`）；✅ Worker 准入、中心租约上限与 `/v1/stats` 实际容量上报已对齐（`PMEV#30` / `PR#43,#45`）；✅ M7 影子严格有效裁决一致性门禁与千笔无有效裁决回归已合入（`PR#37,#42,#46`）；✅ 已启动租约提交守卫与防中心复核自锁已加固（`PR#48`）；✅ 双 Worker 原生 Host 接力联调（`PR#47`）与 **边缘 Slurm 回填 + FairShare + 档位匹配调度**（`PR#50 / PR-S4`）已合入。
  - **红线约束**：西邮旧旁路 3,042 条历史观察（0 明确冲突）不替代新代理窗口，在独立新 `pmev-shadow` 完成连续 72h 零分歧对账前，**严禁生产切流**。

#### 1. 下一阶段核心目标与优先级（基于 `v4.7.0` 新起点）
- **P0 · 重规划环境故障闭环、多文件守卫投产与容量/重试护栏**
  - **重规划核验与多文件守卫收口**：配合主站 `PR#1395`（多文件 `Contract.lean` 与 Tab/标识符隔离）及 `PR#1398` 故障分类，彻底排查并解决线上重规划提案反复返回 `WORKER_ENV_FAULT` 的问题（`ProofMesh#1394`）。
  - **主站/前端容量口径闭环与重试断路器**：在 `PMEV#45` 已完成容量上报对齐基础上，打通主站聚合（`ProofMesh#1383`）与前端三态展示（`proofmesh-web#292`）；治理 `resource_limit` 同输入同配额高频重派放大（230 请求触发 913 次执行），建立中间重派与正式终态分离统计及退避自动升档机制（`PMEV#27` / `R15`）。
- **P1 · Slurm 公平调度与 L1 预热投产、PMEV Mode-M 兼容与 StrongBSD 批次推进**
  - **生产公平调度投产与 L1 冷启动消除**：将 `ProofMesh-Verifier` `dev` 已就绪的 Trusted 多槽并发（`PR#115`）与 Slurm FairShare 调度（`PR#116`）推向下一生产版；基于 `#111` 增量 Mathlib Header 基准推进生产 L1 消除每单 ~3s 冷启动开销（`ProofMesh-Verifier#57`），排查高并发下 Worker 线程创建故障（`ProofMesh#763`）。
  - **三线并行打通首批真实 BSD（T1: 9 模块闭包，`R02–R27`）**：
    1. *站内单根题闭环（`R06–R10`, `R22`）*：修复 `proofmesh-orchestrator` 根证明占位与提前引用依赖阻断项，跑通「站主仅发一题（连续三数）→ 普通成员拆题/复核 → 双人独立交付 → 局部修订另一支回执复用 → 根证明核验」；
    2. *物理试点可靠性（`R02`, `R03`, `R05`）*：两台独立物理机心跳、跨成员签出、断线跨机接管（基于 `PR#47/#48`）、迟到提交 409 拦截与私有 R2 凭据轮换；
    3. *Mode-M 真实模块兼容（`R11–R14`, `R16–R21`, `R23–R24`）*：在西邮隔离中心攻克 `Flat.Dim.Accessor` 首批 9 模块所需的 `@[simp]`、`def`、`import all` 与 `.olean.private` 私有侧车校验（缺侧车、改定义或混装快照必拒），汇合完成 **StrongBSD T1（9 模块）** 多成员拆分、干净重编与唯一根回执签发，再按实测吞吐推进 **T2（第 50 层 160 累计模块）**。
- **P1/P2 · M7 连续 72h 影子切流与 Phase-2 CAS 存储演进**
  - **M7 影子双跑与分阶段切流（`R31–R32`）**：基于 `PMEV#37/#42/#46` 严格有效裁决门禁与通知隔离校验，启动独立新 `pmev-shadow` **连续 72 小时真实流量对账**（强制 `divergence == 0 && lost == 0`），达标后按「先草稿池、后正式队列」及 D12 旧队列归零排空规程分步审批切流。
  - **Phase-2 CAS 与旧桥接清理（P2）**：规划 OleanZ 逐模块压缩、二层冷热缓存与 1-Hop 增量分发（`PMEV#17`）；贯通提交回执与能力迁出（`ProofMesh-Verifier#1`），退役 v3.1/v3.2 旧版 Worker `draft/plan` 兼容桥接（`ProofMesh-Verifier#69`）。

#### 2. 明确不纳入本周期的事项（Non-goals）
- **绝不跳过连续 72 小时新 `pmev-shadow` 零分歧门禁提前切流生产主站**（西邮历史旧旁路 3,042 条记录不计入新代理连续 72h 窗口）。
- **绝不允许含 `sorry` 草稿桩进入正式签名扩展包、正式完成回执或正式积分结算**（`R26`）。
- 在 T1（9 模块）与 T2（160 模块）取得真实社区吞吐和修补量校准数据前，不盲目承诺 StrongBSD 全量 15,523 模块（378 层，T7/T8）的硬性日历截止日（`R28`）。

---

### 各模块开发方向、负责人与关联提案/中控单

| 子方向与仓库 | 关键交付物与验收标准（标注本轮已就绪进展） | 负责人 (Owner) | 关联 Issue / PR / 台账 |
| :--- | :--- | :---: | :--- |
| **生产验证面健全性、公平调度与提速**<br/>`ProofMesh-Verifier` · `ProofMesh` (`pm-lake-merge`) | *(✅ `#1373` 缓存闭包、`Verifier#34` 冻结闭包 overlay 已上线；`#115` 多槽、`#116` FairShare、`#1395` 多文件契约守卫已入 `dev`)*<br/>下一波：`#1394` 重规划环境故障闭环、FairShare 生产发版、Mathlib 增量 Header 降冷启动、主站多档容量聚合、旧兼容桥退役 | `@yanshiqwq`<br/>*(主站接口协同主站组)* | `ProofMesh#1394` (`PR#1398`), `PR#1395`, `#1383` (`PR#1384`), `#763`;<br/>`ProofMesh-Verifier#115`, `#116`, `#57` (`PR#111`), `#1`, `#69` |
| **PMEV 核心服务、沙箱与私有 R2 试点**<br/>`ProofMesh-Edge-Verifier` · `pmev-packs-pilot` · `proofmesh-edge-pilot` | *(✅ `#49` 迁移 008 回滚、`#43/#45` 容量上报、`#48` 提交启动守卫、`#47` 双机接力、`#50` 边缘 FairShare 回填已入 `dev`)*<br/>下一波：物理双机断线接管与私有 R2 轮换、`resource_limit` 退避与升档、Mode-M 模块语法与 `.olean.private` 侧车审计、Phase-2 CAS 演进 | `@yanshiqwq` | `PMEV#27`, `#17` *(已入 `dev`: `#26,#30/#45,#44/#49,#47,#48,#50`)*;<br/>`R01–R05`, `R15–R21`, `R23–R24` |
| **大规模 DAG 编排与 StrongBSD 批次验收**<br/>`proofmesh-orchestrator` · `ProofMesh-Edge-Verifier` | 修复 `pm-orch` 阻断项，验证 1,024 扇入合取树与 378 层降维导入，打通站内「连续三数」单根题全流程，完成 StrongBSD T1（9 模块）→ T2（160 模块）验收 | `@yanshiqwq`<br/>*(站内联调协同主站组)* | `R06–R14`, `R22`, `R25–R30`;<br/>`proofmesh-orchestrator` (`a6fc65ff` / `55379f2`) |
| **M7 连续 72h 影子对账与生产切流**<br/>`ProofMesh-Edge-Verifier` · `proofmesh-orchestrator` · `ProofMesh` | *(✅ `#37/#42/#46` 影子严格有效裁决门禁已入 `dev`)*<br/>下一波：通知隔离实测、独立新 `pmev-shadow` 连续 72h 零协议错误/零健全性分歧对账、D12 旧队列排空与分阶段切流演练（切流公告由 `@XiaoFeng7418` 协同发布） | `@yanshiqwq`<br/>*(公告协同 `@XiaoFeng7418`)* | `R31–R32`, `PMEV docs/M7_SHADOW.md` |
