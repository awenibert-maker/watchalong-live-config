# Watchalong Live Config · 四平台陪看直播间配置 Skill

版本 0.3.1。适用于使用 Codex 的团队成员，在自己的电脑上配置 FaceMarket、FastDH、VivaLive Manager 和 VivaLive 直播运营后台。支持统一读取本地凭据、独立登录、只读连通性检查，以及按平台依赖顺序生成并配置房间。需要网页操作时默认使用 Ego Lite 独立浏览器。

## 1. 安装

准备 Python 3.10+、FFmpeg（含 `ffprobe`）和 Codex。使用 GitHub 下载时还需 Git，并确保自己的 GitHub 账号已获私有仓库访问权限。

在自己的 Codex 项目目录打开终端，执行：

```bash
git clone https://github.com/awenibert-maker/watchalong-live-config.git .agents/skills/watchalong-live-config
```

macOS、Linux、Windows PowerShell 均可使用上述命令。如果收到团队提供的 ZIP，解压后将其中 `watchalong-live-config` 文件夹复制到项目的 `.agents/skills/`，保证最终存在 `.agents/skills/watchalong-live-config/SKILL.md`。已有旧版本的用户请先备份本地修改，再更新或替换 Skill 目录。

在 macOS/Linux 检查依赖：

```bash
python3 --version
ffprobe -version
```

Windows PowerShell 可用 `py -3 --version` 与 `ffprobe -version`。后续示例中的 `python3` 在 Windows 可替换为 `py -3`。

### 安装默认浏览器 Ego Lite

需要网页自动化时使用 Ego Lite。已有 Ego 时直接检查：

```powershell
ego-browser skill
```

若尚未安装，在 [Ego Lite 官网](https://lite.ego.app/) 下载本机版本，完成首次启动引导，然后重新打开终端。也可通过 `npx skills add citrolabs/ego-lite` 安装 `ego-browser` Skill，并按照其系统对应的安装说明操作。Windows PowerShell 可执行 `Get-Command ego-browser` 检查命令是否启用；macOS 可临时执行 `export PATH="$HOME/.local/bin:$PATH"`。在每次网页任务前读取 `ego-browser skill` 输出，完整使用约定见 [browser-operations.md](references/browser-operations.md)。

## 2. 生成并填写本地 credentials.json

在项目目录运行：

```bash
python3 .agents/skills/watchalong-live-config/scripts/credentials.py init
```

Windows PowerShell：

```powershell
py -3 .agents/skills/watchalong-live-config/scripts/credentials.py init
```

命令会输出本机文件路径，通常为 macOS/Linux 的 `~/.config/watchalong-live-config/credentials.json` 或 Windows 的 `%USERPROFILE%\.config\watchalong-live-config\credentials.json`。打开该文件，将下列空值替换成自己有权使用的凭据。仓库中的 `credentials.example.json` 是空白模板。

| JSON 字段 | 填写内容 |
| --- | --- |
| `facemarket.email` / `password` | [FaceMarket](https://facemarket.ai/dashboard/settings/avatar) 网页账号邮箱及密码/卡密，用于编辑形象、底板、知识库和发布 |
| `facemarket.api_key` | FaceMarket 官方 API Key，可选；只有调用官方公开 API 时才使用，网页配置通过账号登录 |
| `fastdh.username` / `password` | [FastDH](https://www.vivalive.ai/fastdh-front/ops/fastdh) 控制台账号及密码/卡密 |
| `manager.email` / `password` | [Manager](https://manager.vivalive.ai/rooms) 邮箱账号及密码/卡密；如果与 FaceMarket 账号相同，填写相同的值 |
| `vivalive.username` / `password` | [VivaLive](https://www.vivalive.ai/vivalive-management/#/categories) 直播运营管理员账号及密码 |

文件使用 JSON 字符串，保留双引号。若密码包含 `"` 或 `\`，需要按 JSON 规则转义。实际凭据只保存在自己电脑的本地文件中；默认目录在项目外，`.gitignore` 也排除了仓库内的 `credentials.json`。避免将填好的文件复制给他人、发进聊天、提交 Git 或放入同步盘。macOS/Linux 初始化文件权限为 600；Windows 请将其保存在自己的用户目录并确保只有本人可访问。

可以使用 `--file` 指定其他文件，或在启动 Codex 的环境中设置 `WATCHALONG_CREDENTIALS_FILE`。该文件路径在不同电脑上独立解析，无需原作者的项目目录、钥匙串或登录会话。

## 3. 检查凭据与后台访问

在自己的项目目录运行：

```bash
python3 .agents/skills/watchalong-live-config/scripts/credentials.py check
python3 .agents/skills/watchalong-live-config/scripts/credentials.py probe
```

`check` 仅检查本地 JSON 及必填项。`probe` 会用自己的凭据分别登录四个平台并尝试读取后台数据，只输出平台名称和检查结果。它不会创建房间、上传素材、修改配置或开播。若 `probe` 失败，核对账号、后台权限、网络以及接口版本；若服务要求验证码或其他交互认证，在 Ego Lite 的平台官方页面完成登录后继续。公开 API Key 是可选字段，`probe` 验证的是网页后台配置权限。

## 4. 在 Codex 中直接调用

打开安装 Skill 的项目，启动一个新对话。如果使用终端版 Codex，可在项目目录执行 `codex`。在对话中输入以下内容，按需替换房间信息和素材路径：

```text
使用 $watchalong-live-config 创建一个英语陪看数字人直播间。
主播名：[主播名]
直播间主题：[主题]
背景视频：[本机 MP4 路径]
直播数字人视频底板：[本机视频路径]
1V1 数字人视频底板：[本机视频路径]
数字人图片底板：[本机图片路径]
所属栏目：[分类]
UserId 来源：[团队授权名单或已分配的唯一 ID]
使用本机 credentials.json 通过 Skill 的 credentials.py 读取凭据及独立认证会话，不输出凭据。
优先使用已验证接口；需要网页操作时，先读取 ego-browser skill，然后使用 Ego Lite 独立任务空间。
依次配置 FaceMarket → FastDH → Manager → VivaLive，保存每个平台实际 ID，并逐项回读核对。
默认陪看不做节目编排，先检查素材，再配置房间；创建后按我明确指定的启用和开播状态执行。
```

Skill 会根据需求准备主播资料、提示词、知识库及背景/封面，并按四平台依赖完成配置。素材路径、选题、账号权限、UserId 名单由使用者自行提供。没有指定启用或开播时，仅完成配置和核对，开播状态由使用者确认。当前版本是由 Codex 驱动的自动化工作流，部分上传或未验证的接口通过 Ego Lite 网页操作；`probe` 通过代表账号具有读取权限，实际写入、发布和播放还需要分别验证。

## 5. 其他调用指令

手动创建房间目录（可改成你的资产目录）：

```bash
python3 .agents/skills/watchalong-live-config/scripts/create_room.py 1223 HostName --root ./配置资产
```

检查已准备好的背景和封面：

```bash
python3 .agents/skills/watchalong-live-config/scripts/check_room.py ./配置资产/1223_陪看_HostName
```

配置关系见 [platform-mapping.md](references/platform-mapping.md)，素材规范见 [media-preparation.md](references/media-preparation.md)，认证会话调用示例见 [authentication.md](references/authentication.md)，API 操作说明见 [api-operations.md](references/api-operations.md)，浏览器操作见 [browser-operations.md](references/browser-operations.md)。

这版对应 FaceMarket、FastDH、Manager、VivaLive 四平台工作流；如果团队后台切换为新版统一运营入口，请先核对接口和配置字段。
