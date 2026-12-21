# Mega Pack Studio · 简体中文

[Русский](ru.md) · [English](en.md) · [Español](es.md)

## 安装和试用

在装有 Codex CLI 的环境中执行以下命令，然后开启新会话。

```sh
codex plugin marketplace add RipIDX/multiply-plugin-codex
codex plugin add mega-pack-studio@mega-pack
codex plugin list
```

在手机上，可以让 Codex 在项目聊天中代为执行这些命令。项目环境需要具备文件和终端访问权限，安装只影响该环境的 Codex 配置。试着说「为 Blender 课程制作一个落地页」。这项任务只需要网页设计。如果还要求制作新的三维模型并展示在网页上，则先创建模型。

## 添加自己的插件

对已安装的插件，可以说「用 csv-export 把表格导出为 CSV，读取或分析时不要用」。如果是新插件，请上传 ZIP 文件并说「添加并安装这个插件，用于导出表格」。文件夹或 ZIP 中只能包含一个插件，且必须有 `.codex-plugin/plugin.json`。安装前请核实来源，并检查命令、钩子和外部连接。

使用 Python 3.9 或更高版本，在克隆的仓库根目录运行以下命令来试用示例插件。

```sh
python3 plugins/mega-pack-studio/skills/goal-router/scripts/plugins.py add examples/csv-export --when "导出表格为 CSV" --exclude "读取 CSV"
python3 plugins/mega-pack-studio/skills/goal-router/scripts/plugins.py install csv-export
python3 plugins/mega-pack-studio/skills/goal-router/scripts/plugins.py list
```

也可以把示例目录换成 ZIP 文件路径。`add` 复制文件并保存规则，`install` 将插件安装到当前 Codex 配置中。安装后请开启新会话。已安装的插件只需使用 `link`，再次执行会替换原来的规则。

```sh
python3 plugins/mega-pack-studio/skills/goal-router/scripts/plugins.py link csv-export --when "导出 CSV" --exclude "仅分析"
python3 plugins/mega-pack-studio/skills/goal-router/scripts/plugins.py unlink csv-export
```

最后一条命令仅移除选择规则。Codex 仍可独立调用已安装的插件。规则只适用于当前项目。请保留 `.mega-pack/` 目录，在其他项目中也应将其加入 Git 忽略列表。如果无法访问文件，规则只在当前会话中有效。遇到问题时，请检查 `codex plugin list`、当前目录和服务访问权限。

## 兼容性检查

可以直接说「检查插件和技能的兼容性」，也可以附上插件 ZIP。在仓库根目录执行以下命令。不指定路径时会检查主插件和 .mega-pack/plugins 中的插件。也可指定插件目录、ZIP 或 SKILL.md 文件。错误会阻止导入和安装，警告需要单独查看。检查不会运行插件代码，也不会验证服务连接。

```sh
python3 plugins/mega-pack-studio/skills/goal-router/scripts/plugins.py check
```
