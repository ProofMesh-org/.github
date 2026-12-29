# #3 [Roadmap] 2027 Q1 验证执行面专项路线图（Baseline v4.7.0）：PMEV 线上灰度公测替旧与 StrongBSD 攻坚

- **链接**: https://github.com/orgs/ProofMesh-org/discussions/3
- **分类**: Roadmap (`roadmap`)
- **标签**: `repo:ProofMesh`, `repo:ProofMesh-Verifier`, `repo:ProofMesh-Edge-Verifier`, `repo:proofmesh-orchestrator`, `mod:host-control-plane`, `mod:verifier-worker`, `mod:ci-release`
- **作者**: @Crescent12138
- **创建时间**: 2026-12-29T15:39:51Z
- **最后更新**: 2026-12-29T17:52:29Z

---

### 规划周期 / 里程碑名称

**Baseline v2026.12.30（`ProofMesh v4.7.0` · `ProofMesh-Verifier ccc6082b/#114` · `participant-v3.5.4` · `PMEV dev @ e533f74b`） → 2027 Q1 PMEV 线上灰度公测替旧与 StrongBSD 模块化验证演进规划**

---

### 核心目标与优先级排序（P0 / P1 / P2）

#### 0. 验证面基线快照与务实换代策略（Verification Baseline v4.7.0）
- **专项负责人（Owner）**：`@yanshiqwq`（主站切换配置与容量接口协同主站组 `@Hengbote`、`@IssacL04`、`@zhu-chen`、`@Crescent12138`；公测算力激励对接主站独立积分微服务；公测公告与文档协同 `@XiaoFeng7418`）。
- **现役生产基线（过渡期兜底基座）**：
  - `ProofMesh-Verifier`（`main @ ccc6082b` / `PR#114`）+ `participant-v3.5.4`（Lean 4.36.0）当前稳定承载线上验证；✅ `ProofMesh#1373`（`pm-lake-merge` 传递依赖闭包与并发淘汰）已正式结案；✅ 私有 overlay 增量验证冻结闭包（`Verifier PR#34`）已上线。
- **PMEV（`ProofMesh-Edge-Verifier / pm-aegis`）务实换代路线**：
  - `PMEV dev @ e533f74b` 已合入多模块边缘闭包与中心官方内核复核（`PR#26`）、迁移 `008` 同库回滚兼容（`PR#49`）、容量统计对齐（`PR#43,#45`）、已启动租约提交守卫与防中心自锁（`PR#48`）、双 Worker 原生接力（`PR#47`）及边缘 FairShare 回填调度（`PR#50`）。
  - **不做繁琐百分比分档教条**：结合团队 ~20 人精干协作规模，直接走**「线上灰度环境首批成员实机试用 → 开放公测大家实际用着稳定无问题 → 直接全量切流并将老 `ProofMesh-Verifier` 方案下线」**的敏捷换代节奏。

#### 1. 下一阶段核心目标与优先级
- **P0 · PMEV 线上灰度实机试用与核心阻塞项收口**
  - **拉起线上灰度实机试用**：打通主站至 PMEV 的线上灰度链路（过渡期保留老 `ProofMesh-Verifier` 随时可一键切回兜底），先由团队内几名核心成员与节点实机跑真实草稿与证明任务，在真实使用中快速修掉长尾问题（包括 `PMEV#27` 同配额 `resource_limit` 重复重派退避升档）。
  - **重规划环境故障与验证池状态对齐**：配合主站 `PR#1395`（多文件 `Contract.lean` 守卫）与 `PR#1398` 彻底解决线上重规划反复返回 `WORKER_ENV_FAULT` 的问题（`ProofMesh#1394`）；打通主站 `/api/verifiers` 与前端验证池容量展示（`ProofMesh#1383`、`proofmesh-web#292`）。
- **P1 · PMEV 开放公测、替旧下线与 StrongBSD 模块化实战**
  - **开放公测与旧方案退役**：
    1. *公测放开与算力积分联动*：整理好 `pmev-packs-pilot` / `proofmesh-edge-pilot` 一键接入包（Linux NS 沙箱、签名 `.lcas` Lean 4.36.0 扩展包、自动内存预算与空闲预热）及简要接入文档（协同 `@XiaoFeng7418` 发布），开放全员及外部测试节点接入，并将中心内核复核通过的有效算力事件对接至新拆解的**独立积分微服务**；
    2. *跑稳直接替旧下线*：在团队与公测节点实际使用确认稳定、无健全性分歧后，**直接将线上验证全量切换至 PMEV，并正式下线老 `ProofMesh-Verifier` 方案**（避免双栈长期并行维护损耗）。
  - **StrongBSD 首批真实模块攻坚（T1: 9 模块 → T2: 160 模块）**：
    1. 修复 `proofmesh-orchestrator` 根证明占位与提前引用依赖阻断项，跑通站内「连续三数」单根题拆题、交付、局部修订回执复用与根核验闭环；
    2. 补齐 Mode-M 真实模块兼容（`@[simp]`、`def`、`import all` 与 `.olean.private` 私有侧车校验），在 PMEV 公测池上完成 **StrongBSD T1（9 模块）** 多成员拆分重编与唯一根回执签发，再按实测吞吐推进 **T2（第 50 层 160 累计模块）**。
- **P2 · Phase-2 CAS 极速分发与归档收尾**
  - 随公测节点增加推进 Phase-2 CAS（OleanZ 逐模块压缩、二层冷热缓存与 1-Hop 增量分发，`PMEV#17`）；在 PMEV 完成替旧切换后，对 `ProofMesh-Verifier` 做最终归档收尾。

#### 2. 刚性安全红线（Safety Guardrails & Non-goals）
- **边缘执行必经中心官方内核复核**：无论灰度试用还是公测及正式替旧，绝不关闭 `pmev-arbiter` 中心官方 Lean 内核复核与题面锁定；绝不允许含 `sorry` 草稿桩进入正式签名扩展包、正式完成回执或积分结算。
- **不在即将被替换的老 `ProofMesh-Verifier` 上追加重型新特性投入**：除过渡期兜底所需的必要稳定性保障外，新调度与缓存优化精力集中投向 PMEV。

---

### 各模块开发方向、负责人与关联提案/中控单

| 子方向与仓库 | 关键交付物与验收标准 | 负责人 (Owner) | 关联 Issue / PR / 台账 |
| :--- | :--- | :---: | :--- |
| **PMEV 线上灰度试用、开放公测与替旧下线**<br/>`ProofMesh-Edge-Verifier` · `pmev-packs-pilot` · `proofmesh-edge-pilot` · `ProofMesh` | *(✅ `#26` 边缘闭包中心复核、`#45` 容量上报、`#48` 提交守卫、`#49` 迁移回滚、`#50` FairShare 已入 `dev`)*<br/>下一波：首批成员线上灰度实机试用 & `#27` 退避修复 → 一键公测包开放接入 & 算力对接独立积分服务 → **实际用稳后全量切流并下线老 `ProofMesh-Verifier`** | `@yanshiqwq`<br/>*(主站切换协同主站组；公告协同 `@XiaoFeng7418`)* | `PMEV#27`, `ProofMesh#1383`, `proofmesh-web#292` |
| **大规模 DAG 编排与 StrongBSD 公测实战**<br/>`proofmesh-orchestrator` · `ProofMesh-Edge-Verifier` | 修复 `pm-orch` 阻断项，打通站内「连续三数」单根题全流程，补齐 Mode-M 模块语法与 `.olean.private` 侧车审计，在 PMEV 上完成 StrongBSD T1（9 模块）→ T2（160 模块）验收 | `@yanshiqwq`<br/>*(站内联调协同主站组)* | `R06–R30`;<br/>`proofmesh-orchestrator` (`a6fc65ff` / `55379f2`) |
| **主站合并核验加固与过渡期兜底**<br/>`ProofMesh` (`pm-lake-merge`) · `ProofMesh-Verifier` | *(✅ `#1373` 缓存闭包已结案、`#1395` 多文件守卫已入 `dev`)*<br/>下一波：`#1394` 重规划 `WORKER_ENV_FAULT` 根因闭环；老 `ProofMesh-Verifier` 保持过渡期稳定兜底直至下线 | `@yanshiqwq`<br/>*(协同主站组)* | `ProofMesh#1394` (`PR#1398`), `PR#1395` |
| **Phase-2 CAS 带宽演进**<br/>`ProofMesh-Edge-Verifier` | OleanZ 逐模块压缩、二层冷热缓存与 1-Hop 增量分发 | `@yanshiqwq` | `PMEV#17` |
