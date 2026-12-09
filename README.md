# Skill Menu Language Switch

让 AI Agent **原有技能菜单里的介绍文字**显示为你熟悉的语言。安装后仍在 Codex 输入 `$`，在支持的 Grok Build 中输入 `/`。命令、技能名、快捷键和技能正文保持原样。

| 原生菜单中的技能 | English | 简体中文 |
|---|---|---|
| Batch edit photos | Apply a consistent look across a set of photos. | 批量调整照片，让一组图片的风格保持一致 |
| 3D Chladni Render | Render deterministic audio-reactive 3D Chladni motion | 把声音渲染成随节奏变化的三维克拉尼粒子动画 |

### 让 Agent 安装

将下面这句话发给有本机文件和终端权限的 Agent：

> 从 https://github.com/AxSa3m/skill-menu-language-switch 安装技能菜单语言切换工具到 Codex，按我的系统显示语言应用翻译。如果有未收录的技能，请用工具导出缺项、翻译并导入，然后告诉我如何在原生菜单中验证。

也可以自行安装。需要 Python 3.9+、Git 和可写的个人技能目录。安装器会复用已有 PyYAML，首次安装缺少依赖时会用 pip 将其装到这个技能的私有目录。

```sh
git clone https://github.com/AxSa3m/skill-menu-language-switch.git
cd skill-menu-language-switch
python install.py --host codex
```

macOS 或 Linux 上可将 `python` 换成 `python3`。Grok Build 用户将宿主参数改为 `--host grok`。安装后重新打开原生菜单；如果客户端保留了旧文案，重启客户端再看一次。

### 切换语言与恢复

在 Codex 选中 `$skill-menu-language`，然后输入 **切换为日语**、**跟随系统语言**、**为新装的技能刷新翻译** 或 **恢复原文**。Grok Build 中的入口是 `/skill-menu-language`。仓库名末尾有 `-switch`，菜单命令采用较短的技能名。

也可以在克隆的仓库中直接运行：

```sh
python skill_language.py --host codex --language ja
python skill_language.py --host codex --language auto
python skill_language.py --host codex --language original
```

脚本直接运行需要 PyYAML；若依赖由安装器安装，请运行已安装技能目录中的脚本。默认跟随系统语言，每次安装、应用或刷新时读取。手动选择按宿主保存。内置简中、繁中、英文、日文；英文原文可以直接复用，繁中词条由简中转换。新技能和其他语言可由调用工具的 Agent 一次性补译。

### 宿主兼容性

| 宿主 | 写入的显示字段 | 验证情况 |
|---|---|---|
| **Codex · `$` 技能** | `agents/openai.yaml → interface.short_description` | Windows 桌面版的本地技能发现接口已读到中文，包括 gstack。远程插件也可以向同一菜单提供独立的介绍。 |
| **Codex · `@` 插件** | 插件清单的 `interface.shortDescription`，或可移植清单的 `extensions.com.openai.interface.shortDescription` | 本地插件目录接口已验证 Browser、Template Creator 和 REA 的中文介绍。远程目录提供的文案另见下文。 |
| **Grok Build** | `SKILL.md` 元数据中的 `metadata.short-description` | 上游斜杠菜单源码优先使用该字段；本项目测试验证写入和逐字节恢复。尚未做 Grok 客户端实机验收。 |
| **Claude Code** | 当前适配器跳过写入 | Claude 的 `description` 同时用于自动选择技能。可以通过 Claude 安装或操作其他宿主的适配器；本版不替换 Claude 自己的菜单简介。 |

Codex 默认扫描个人技能、共享技能和本机插件缓存中每个包的最新数字版本。扫描数量可能包含缓存中未启用的插件和重复安装。Grok 默认处理 `~/.grok/skills`。要处理项目技能、Grok 自定义技能目录或兼容目录，显式传入 `--root PATH`；可重复指定，替代默认扫描范围。其他宿主需要确认它实际读取的显示字段后再适配。

在 Codex 上，也会检查已安装的本地版本（`local`）、托管的 bundled 市场及 primary-runtime 市场来源。若要处理指定插件的介绍，`--root` 指向包含清单的插件根目录即可。插件 ID、名称、长描述、权限、MCP 配置与启动命令都保留原值。

### 为什么同一个菜单仍可能出现英文？

桌面客户端既可以从本地目录读取介绍，也可以直接显示远程发布记录中的介绍。后者的技能项可能没有本地文件路径。同一个 Adobe 技能的安装副本中可以是中文，而 `$` 里的灰字仍来自远程英文记录。`@` 中的 Sites 等远程插件也可能如此。输出中的 `matched`、`missing` 仅统计扫描到的本地元数据，不衡量屏幕上的翻译覆盖率。重启可以刷新本地文案，服务端记录仍由发布方提供。工具不会拦截网络请求或改写客户端程序来替换这些字符串。

[Codex 技能文档](https://developers.openai.com/codex/skills/) · [Grok 技能格式](https://github.com/xai-org/grok-build/blob/main/crates/codegen/xai-grok-pager/docs/user-guide/08-skills.md) · [Grok 斜杠菜单实现](https://github.com/xai-org/grok-build/blob/main/crates/codegen/xai-grok-shell/src/session/slash_commands.rs) · [Claude Code 技能格式](https://code.claude.com/docs/en/skills)

### 新技能、其他语言和插件更新

翻译按**技能名和原始介绍**匹配。输出中的 `missing` 表示尚未收录的原文条数，未知项保留当前文案。下面的命令示范扩展法语。导出的 JSON 每行只需填写 `translation`，可以让当前 Agent 代填，之后在本地重复使用。

```sh
python skill_language.py --host codex --language fr --export-missing missing-fr.json
# Fill each translation and save the result as ready-fr.json.
python skill_language.py --host codex --language fr --import-translations ready-fr.json
```

安装和切换时一次性写入显示元数据。打开菜单或按键时没有翻译请求、后台进程或额外的菜单渲染代码。系统语言改变、新装技能或插件升级后，运行一次刷新即可检查变化。这套机制不依赖修改宿主可执行文件，也不需要翻译服务的 API Key。

每个修改过的文件都有本地恢复记录。若源文件被其他程序改写，工具会报告冲突并跳过，方便保留用户修改。状态目录为 Windows 的 `%LOCALAPPDATA%/skill-menu-language` 或其他平台的 `${XDG_STATE_HOME:-~/.local/state}/skill-menu-language`。恢复原文后，可以移除安装器创建的 `skill-menu-language` 技能目录。保留状态目录有助于恢复其他宿主仍在使用的翻译。

### English quick start

Localize descriptions **inside the existing skill picker**. Clone the repository and run `python install.py --host codex` or `python install.py --host grok`. Reopen the native picker. Select `skill-menu-language` and ask it to switch languages, refresh after an update, or restore the originals. The default follows the OS locale at installation or refresh. The translation pass runs outside the keystroke path. Claude Code has no display-only adapter in this release.

### 开发与测试

```sh
python -m pip install PyYAML
python -m unittest discover -s tests -v
```

测试覆盖切换、幂等刷新、保留文件其它字段、逐字节恢复、外部修改保护、宿主适配和导入新语言。提交适配器时请附上宿主读取该字段的依据，以及确认技能标识和执行正文不变的测试。

[MIT License](LICENSE)
