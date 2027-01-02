#!/usr/bin/env python3
"""Sync ProofMesh Organization Discussions (Pinned Index, Roadmap, Decisions, Active Proposals)
into deterministic Markdown files under context/ for human developers and AI Coding Agents.
"""

from __future__ import annotations

import json
import os
import pathlib
import sys
import urllib.request

OWNER = os.environ.get("GITHUB_REPOSITORY_OWNER", "ProofMesh-org")
REPO = os.environ.get("SYNC_SOURCE_REPO", ".github")
GRAPHQL_URL = os.environ.get("GITHUB_GRAPHQL_URL", "https://api.github.com/graphql")

QUERY = """
query($owner: String!, $name: String!) {
  repository(owner: $owner, name: $name) {
    pinnedDiscussions(first: 10) {
      nodes {
        discussion {
          number
          title
          url
          updatedAt
          category { name slug }
          labels(first: 20) { nodes { name } }
          body
        }
      }
    }
    discussions(first: 100, orderBy: {field: UPDATED_AT, direction: DESC}) {
      nodes {
        number
        title
        url
        createdAt
        updatedAt
        author { login }
        category { name slug }
        labels(first: 20) { nodes { name } }
        body
      }
    }
  }
}
"""


def graphql_request(token: str, query: str, variables: dict) -> dict:
    payload = json.dumps({"query": query, "variables": variables}).encode("utf-8")
    req = urllib.request.Request(
        GRAPHQL_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "ProofMesh-Context-Sync/1.0",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    if "errors" in data:
        raise RuntimeError(f"GraphQL errors: {data['errors']}")
    return data["data"]


def labels_of(node: dict) -> list[str]:
    return [n["name"] for n in (node.get("labels") or {}).get("nodes", [])]


def format_labels(labels: list[str]) -> str:
    return ", ".join(f"`{lb}`" for lb in labels) if labels else "*(无标签)*"


def write_item_markdown(directory: pathlib.Path, prefix: str, nodes: list[dict]) -> None:
    directory.mkdir(parents=True, exist_ok=True)
    expected_files: set[str] = set()
    for d in sorted(nodes, key=lambda x: x["number"]):
        fname = f"{prefix}-{d['number']:04d}.md"
        expected_files.add(fname)
        lbs = labels_of(d)
        author = (d.get("author") or {}).get("login", "unknown")
        content = (
            f"# #{d['number']} {d['title']}\n\n"
            f"- **链接**: {d['url']}\n"
            f"- **分类**: {d['category']['name']} (`{d['category']['slug']}`)\n"
            f"- **标签**: {format_labels(lbs)}\n"
            f"- **作者**: @{author}\n"
            f"- **创建时间**: {d['createdAt']}\n"
            f"- **最后更新**: {d['updatedAt']}\n\n"
            f"---\n\n"
            f"{d['body'].rstrip()}\n"
        )
        (directory / fname).write_text(content, encoding="utf-8")

    for existing in directory.glob(f"{prefix}-*.md"):
        if existing.name not in expected_files:
            existing.unlink()


def lampas_names(text: str) -> str:
    """Use current project names in the index, preserving issue links and stored IDs."""
    for old, new in (("Bench-725", "Bench-LAMPAS"), ("KB-725-1227", "KB-LAMPAS")):
        text = text.replace(old, new)
    for label in ("研究台", "学科研究台", "独立大黑板", "大黑板", "/ PMEV"):
        text = text.replace("725 " + label, "LAMPAS " + label)
    return text.replace("| 725: @", "| LAMPAS: @")


def main() -> int:
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if not token:
        print("ERROR: GITHUB_TOKEN or GH_TOKEN is required", file=sys.stderr)
        return 1

    repo_root = pathlib.Path(__file__).resolve().parent.parent
    context_dir = repo_root / "context"
    context_dir.mkdir(parents=True, exist_ok=True)

    data = graphql_request(token, QUERY, {"owner": OWNER, "name": REPO})
    repo_data = data["repository"]

    pinned = [
        n["discussion"]
        for n in (repo_data.get("pinnedDiscussions") or {}).get("nodes", [])
        if n.get("discussion")
    ]
    discussions = (repo_data.get("discussions") or {}).get("nodes", [])

    # The pinned index and the Q1 roadmap predate the repository rename.
    for post in pinned + discussions:
        if post["number"] in (1, 2):
            for field in ("title", "body"):
                post[field] = lampas_names(post[field])

    roadmaps = [d for d in discussions if d["category"]["slug"] == "roadmap"]
    decisions = [d for d in discussions if d["category"]["slug"] == "decisions"]
    proposals = [d for d in discussions if d["category"]["slug"] == "proposals"]
    coordinations = [d for d in discussions if d["category"]["slug"] == "coordination"]

    write_item_markdown(context_dir / "decisions", "DEC", decisions)
    write_item_markdown(context_dir / "roadmap", "ROADMAP", roadmaps)

    active_decisions = [d for d in decisions if "status:已废弃" not in labels_of(d)]
    deprecated_decisions = [d for d in decisions if "status:已废弃" in labels_of(d)]
    active_proposals = [
        d for d in proposals if "status:讨论中" in labels_of(d) or not any(l.startswith("status:") for l in labels_of(d))
    ]
    accepted_proposals = [d for d in proposals if "status:已采纳" in labels_of(d)]
    active_coordinations = [
        d for d in coordinations if "status:已废弃" not in labels_of(d) and "status:已否决" not in labels_of(d)
    ]

    lines: list[str] = [
        "# ProofMesh 全局讨论区上下文自动快照（AI & 开发者速查）",
        "",
        "> 本文件由 `.github/workflows/sync-context.yml` 自动从 [ProofMesh 组织级 Discussions](https://github.com/orgs/ProofMesh-org/discussions) 同步生成，请勿手工直接修改。",
        "",
        "## 📌 全局置顶帖（Pinned Discussions）",
        "",
    ]

    if pinned:
        for p in pinned:
            lines.append(f"- **[#{p['number']} {p['title']}]({p['url']})** — 分类: `{p['category']['name']}` · 更新于 `{p['updatedAt']}`")
    else:
        lines.append("- *(当前暂无全局置顶帖，或索引帖待置顶)*")

    lines.extend(["", "## 🗺️ 开发规划（Roadmap）", ""])
    if roadmaps:
        for r in roadmaps:
            lines.append(
                f"- **[#{r['number']} {r['title']}]({r['url']})** "
                f"([本地归档](./roadmap/ROADMAP-{r['number']:04d}.md)) — {format_labels(labels_of(r))}"
            )
    else:
        lines.append("- *(暂无独立 Roadmap 帖，详见下方全局索引帖正文)*")

    lines.extend(["", "## ⚖️ 现行有效架构决策（Active Decisions）", ""])
    if active_decisions:
        for d in active_decisions:
            lines.append(
                f"- **[#{d['number']} {d['title']}]({d['url']})** "
                f"([本地归档](./decisions/DEC-{d['number']:04d}.md)) — {format_labels(labels_of(d))}"
            )
    else:
        lines.append("- *(暂无独立 Decisions 归档帖，既有架构边界详见全局索引帖正文)*")

    if deprecated_decisions:
        lines.extend(["", "### 历史已废弃决策（Deprecated Decisions）", ""])
        for d in deprecated_decisions:
            lines.append(
                f"- ~~[#{d['number']} {d['title']}]({d['url']})~~ "
                f"([本地归档](./decisions/DEC-{d['number']:04d}.md)) — {format_labels(labels_of(d))}"
            )

    lines.extend(["", "## 💡 进行中的设计提案（Active Proposals）", ""])
    if active_proposals:
        for p in active_proposals:
            lines.append(f"- **[#{p['number']} {p['title']}]({p['url']})** — {format_labels(labels_of(p))}")
    else:
        lines.append("- *(当前无讨论中的提案)*")

    if accepted_proposals:
        lines.extend(["", "### 已采纳提案（Accepted Proposals）", ""])
        for p in accepted_proposals:
            lines.append(f"- **[#{p['number']} {p['title']}]({p['url']})** — {format_labels(labels_of(p))}")

    lines.extend(["", "## 🔗 跨仓协调（Cross-Repo Coordination）", ""])
    if active_coordinations:
        for c in active_coordinations:
            lines.append(f"- **[#{c['number']} {c['title']}]({c['url']})** — {format_labels(labels_of(c))}")
    else:
        lines.append("- *(当前无活跃跨仓协调帖)*")

    # Embed primary index post body (pinned first, or discussion #1 / Announcements index post)
    index_post = pinned[0] if pinned else next(
        (d for d in discussions if "上下文索引" in d["title"] or "Context Index" in d["title"]),
        None,
    )
    if index_post:
        lines.extend(
            [
                "",
                "---",
                "",
                f"## 📖 主索引帖全文镜像（#{index_post['number']} {index_post['title']}）",
                "",
                f"> 原帖地址：{index_post['url']} （最后更新：`{index_post['updatedAt']}`）",
                "",
                index_post["body"].rstrip(),
                "",
            ]
        )

    (context_dir / "INDEX.md").write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")
    print(f"Synced context index successfully ({len(discussions)} discussions scanned).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
