# 编排者交接文档

写给接手这个知识库的下一个编排者会话（主会话）。规范本身不在这里重复：代码见 [AGENTS.md](AGENTS.md)，写法见 [CONTENT_GUIDE.md](CONTENT_GUIDE.md)，写作流程与作者的长期偏好见 [AUTHORING.md](AUTHORING.md)（尤其 §12、§12.1）。本文件记录这些文档之外的东西：站点现状、编排者自用的工具、反复踩过的坑。截至 2026-12-29。

## 1. 现状

7 个学科、62 门课程，约 1280 个页面（每个页面中英文各一份），全部上线。中英文都已写完，词条检查 `terms` 全站为 0。

| 学科 | 课程（章数） |
|---|---|
| 1 离散数学 | 1.1 数理逻辑 (5)、1.2 集合论 (4)、1.3 代数结构 (6)、1.4 图论 (7) |
| 2 数学 | 2.1 线性代数 (13)、2.2 微积分 (16)、2.3 复变函数 (8)、2.4 常微分方程 (14)、2.5 偏微分方程 (8) |
| 3 统计学 | 3.1 概率论 (16)、3.2 统计推断 (8)、3.3 线性回归分析 (14)、3.4 多元统计分析 (12)、3.5 统计计算与软件 (9)、3.6 非参数统计 (15)、3.7 贝叶斯统计 (14)、3.8 实验设计与分析 (13)、3.9 因果推断 (15) |
| 4 计算机科学 | 4.1–4.11、4.13、4.14 已完成；**4.12 计算机网络原理为空**（作者尚未修读，约 2027 年） |
| 5 物理学 | 5.1 力学 (8)、5.2 热学 (4)、5.3 电磁学 (10)、5.4 光学 (3)、5.5 量子物理 (6) |
| 6 化学 | 6.1 无机 (15)、6.2 结构化学 (21)、6.3 物理化学 (21)、6.4 分析 (15)、6.5 有机 (33)、6.6 化学生物学 (19) |
| 7 生物学 | 7.1–7.19 共 19 门，合计约 700 章 |

**唯一的待办**：4.12（等作者上传资料，按 AUTHORING §2 的完整流程走）。作者在 2026-12-29 明确决定**不做**的事（不要再作为待办提出）：部署体积瘦身、统计学页面中 `EF` 被符号规则改成 $\mathbb{E}F$ 的问题（写作时写成 `{E}F` 绕开）、6.2.21"水分子夺氢机理"的改名。*Campbell Biology: Concepts & Connections* 保持第 10 版。

## 2. 编排者的工具

### 2.1 验证并推送

全量严格构建在一个独立的 git worktree 里跑，主工作区可以继续写作；构建失败就不推送。脚本（作者机器上在 `~/.cache/wiki-verify.sh`，副本在 `.handoff/tools/`）：

```bash
#!/bin/bash
# Verify HEAD of the main repo in the verification worktree; push only if everything passes.
set -o pipefail
R=/path/to/personal-wiki-site
cd ~/.cache/wiki-verify-wt || exit 1      # one-time: git worktree add ~/.cache/wiki-verify-wt && pnpm install there
SHA=$(git -C "$R" rev-parse HEAD); git checkout -q --detach "$SHA" || exit 1
out=$(pnpm -s wiki build --strict 2>&1)
echo "$out" | grep -A1 -E "error|warning|content build" | grep -v "rendered content" | tail -30
echo "$out" | grep -q "content build ok" || { echo "BUILD FAILED: not pushing"; exit 1; }
npx tsc --noEmit -p . || { echo "TSC FAILED"; exit 1; }
t=$(node --test scripts/wiki/wiki.test.ts 2>&1); echo "$t" | grep -E "^ℹ (pass|fail)"
echo "$t" | grep -q "^ℹ fail 0" || { echo "TESTS FAILED"; exit 1; }
s=$(pnpm -s wiki status 2>&1 | grep -E "^\S+→\S+ +stale"); [ -n "$s" ] && { echo "STALE TRANSLATIONS (pushing anyway):"; echo "$s"; }
git -C "$R" push -q origin "$SHA:refs/heads/main" && echo "pushed $SHA"
```

- 后台运行：`bash ~/.cache/wiki-verify.sh > ~/.cache/wiki-verify-last.log 2>&1`，约 10–20 分钟，占用约 7 GB 内存。它只验证**已提交**的 HEAD。
- 它不跑 eslint（CI 会跑）；只改内容时无关紧要，改代码时先本地 `pnpm check`。
- 曾经用 `grep | tail` 的管道判断成败，结果推送了失败的构建：判断必须看 `content build ok` 这一行。

### 2.2 部署

推送到 `main` 后 GitHub Actions 构建并部署，约 30 分钟。机器上没有 `gh`，用公开 API 查看：

```bash
curl -s "https://api.github.com/repos/zf-li23/personal-wiki-site/actions/runs?per_page=2" | grep -E '"(status|conclusion|head_sha)"'
```

连续两次推送时前一次常被取消（`cancelled`），只看最新一次。偶发失败通常是 `deploy-pages` 上传超时（产物约 550–600 MB），重新运行即可。CI 日志需要登录才能看，必要时请作者贴出。

### 2.3 内容命令的耗时与限制

| 命令 | 耗时 | 说明 |
|---|---|---|
| `pnpm wiki lint <ids>` | 20 秒–2 分钟 | 只渲染所在课程；`lint 7`（学科页）会渲染整个生物学，约 10 分钟 |
| `pnpm wiki terms <课程>` | 10–20 分钟 | 全量构建；"forward use" 只供参考，缺定义处必须为 0 |
| 全量构建 | 10–20 分钟 | 同一时间只能跑一个（terms、verify、build 都算） |

写作智能体只能跑 `fix` 和 `lint`；全量检查由编排者在提交后统一跑。

### 2.4 词条合并

- 系统的 `python3` 缺 `yaml` 模块，用 `/usr/bin/python3 scripts/merge_terms.py <yaml> "<节注释>"`。节注释要与 `content/glossary.yaml` 中的注释行逐字一致（如 `"# chemistry: structural chemistry (6.2)"`），先预览，再加 `--apply`。
- 冲突的条目会被跳过，需要手工加：常见的是新词条的中文名与已有词条的**别名**相同。即使两者的 `scope` 不重叠，脚本也报冲突；确认范围不重叠后用 sed 插入。
- 同名异义的处理方式：给两个词条加互不重叠的 `scope`（例：6.2 的"滑移面" glide plane 限定 `["6.2","7.6.10"]`，胶体化学的"滑动面"限定 `["6.3","7.6.6"]`）。

### 2.5 资料预处理

- `python3 scripts/prep_sources.py`：带路径运行时只替换这些文件的输出；不带路径会重建全部。扫描版 PDF 只会被标成 SCANNED，不做 OCR。
- OCR：用临时 venv 装 RapidOCR 与 PyMuPDF（`uv venv .venv && uv pip install --python .venv/bin/python rapidocr-onnxruntime pymupdf`，uv 缓存里已有 wheel，很快）。脚本副本在 `.handoff/tools/ocr_pdf.py`、`epub2txt.py`。OCR 后不要再把这些 PDF 交给 prep_sources（会用 SCANNED 占位覆盖 OCR 文字），INDEX 行手工补。
- 智能体逐页看课件图片会让一个任务消耗 60–70 万 token：先读文字，只看必要的小图（AUTHORING §4）。

## 3. 反复出现的问题

复核报告与全量检查时优先查这些：

- **重复的定义处**：后写的章节把已有概念写成"名称（English）"或英文斜体，就成了第二个定义处，全量构建报错。修法：后出现的一处改成加粗（链接）；如果改的是源语言文件，记得重新 `stamp`。新词条也可能"落"在更早页面的斜体上（例如某页早已写了 *flow cytometry*），该页的中文译文就需要补"名称（English）"。只有全量构建能发现这类跨课程问题。
- **机械加粗的错误**：脚本式加粗会产生错义链接（are/ARE、Start、enhancer），还会切断词语（水**平动**量、完**全反射**）。任何加粗轮次之后都要逐条看新增的粗体；最好让智能体不要用脚本加粗。
- **推理方向写反**：审阅智能体有时论证一个方向、写成相反的结论。化学与数学的修改要逐条核对。
- **改编号后的链接文字**：重排编号只会更新链接目标，不会更新链接文字（`[7.2](/7.3)`）。重排后扫描文字与目标不一致的链接。
- **例题框**：例题之后若还有一般性讨论，要用 `:::` 结束编号对象框（CONTENT_GUIDE §3.1），否则讨论会被吞进框内。
- **绘图脚本的数值精度**：不能依赖机器精度级的收敛（例如 Newton 法 `tol=1e-15` 在本地收敛、在 CI 上失败）。
- **译者顺带修改源语言**：允许修正明确的错误，但每一处都要复核；修改后先 stamp 再提交。
- **定时唤醒**：安排唤醒前先看 `date`；作者说"今晚 X 点"指下一次出现的那个时刻。
- **作者说过的信息先查 `sources/REQUEST.md`**，不要重复询问。作者的回答原文都要写进这个文件。

## 4. 开始一门新课程

1. 作者把资料放进 `sources/`；把作者的说明原文写进 `sources/REQUEST.md`，然后运行 `prep_sources.py`。
2. 派发 plan 智能体，产出 `sources/PLAN-<课程>.md`。按 AUTHORING §12.1，规划后直接建页撰写，规划摘要发给作者但不等回复。
3. 写一份通用的 extract 任务单（`sources/tasks/<课程>-extract-card.md`），每组智能体只附加范围、资料页码和规划原文。并行时各用独立的临时目录。
4. 每组完成：合并词条 → `lint` → 提交。随即派发翻译（轻量模型）。
5. 全部完成：`terms <课程>` 为 0 → verify 推送 → 确认部署成功 → 询问作者课程页信息（感想、课号与课程名、参考书）→ overview → 推送。
6. 作者确认后删除该课程的资料（`sources/` 下的课件、`text/`、`pages/` 中对应的文件，以及规划和任务单），不做备份。

## 5. 本地私有材料

`.handoff/` 不进仓库（列在 `.git/info/exclude` 中），里面有编排者完整记忆的导出（`.handoff/memory/`，`MEMORY.md` 是索引）和上述工具脚本，以及一份私有交接说明。仓库公开，作者个人的、与知识库无关的事项只记在那里。
