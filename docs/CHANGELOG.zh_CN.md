<p align="right">
  <strong>简体中文</strong> · <a href="CHANGELOG.md">English</a>
</p>

# Changelog

> **由发布负责人维护：** 普通功能、应用和文档 PR 不修改本文件。创建发布 tag 前，
> 发布负责人检查已合并的用户可见变化，并与 `CHANGELOG.md` 同步更新。当前
> `Unreleased` 下的条目是下次发布的待核对内容，不是已经定稿的发布历史。

## Unreleased

暂无待发布变更。

## v0.8.2 - 2026-12-02

- 优化 Muse 蓝牙配对流程：当设备已保存可用 Wi-Fi 时，配对阶段自动跳过手机端重选网络与输入密码步骤；蓝牙广播名称精简为 `MuseGadget-Pass-XXXXXX`，并增加 NVS 凭据写入空间不足时的先擦后写容错。
- 网页配置台支持直接修改已保存助手（包括 Muse、OpenClaw 和 Hermes）的显示名称，可在「连接设置」中与代理线路一并保存。

## v0.8.1 - 2026-11-27

- 统一网页配置台与设备端的 Muse 助手入口，SDK token 纳入「保存配置」一次提交，设备端配对入口移至「设置 → 助手 → Muse 配对」。
- 修复 Muse BLE Link 的 GATT 句柄、特征属性、gadget 类别与单次按键确认流程，并在配对期间保持唤醒，使 Muse App 可稳定发现并完成绑定。
- 新增 22 × 22 Muse 状态栏图标；Muse 未单独配置代理时自动继承设备上已有的 Shadowsocks 线路。
- 修复 Muse 语音提问的内存不足与大帧截断问题：单帧 Noise 负载与 NDJSON 事件原地解析、单帧接收容量提升至 14 KB，支持多段回复链收敛，发送失败且无可重试录音时清理空对话占位。
- 录音增量擦除改为每次单扇区（4 KB）并将 I2S DMA 缓冲扩大至 100 ms，消除每 0.5 秒擦除导致的吞字；上传 Muse 前裁切前 120 ms 唤醒满幅冲击并做 80 Hz 高通滤波与人声增益归一化，修复语音被误识别为外文乱码的问题。

## v0.8.0 - 2026-11-27

- 新增 Muse 直连，支持设备保存 SDK token、蓝牙配对、语音提问和文字回复。
- 保留 OpenClaw 与 Hermes 的配对、凭据和网关协议兼容性。
- 每个助手新增直连或 Shadowsocks 独立线路，Muse 直连也可使用代理。
- 网页配置台新增 Muse token、配对说明和助手线路编辑。

## v0.7.7 - 2026-11-18

- 旋转按键位图改为在 LVGL 锁内复用，避免回复页栈溢出；构建强制主循环和界面代码每个栈帧不超过 768 字节。
- 保留 ESP-IDF 必需的对端证书依赖以恢复 TLS 1.3，构建拒绝静默降级；日志区分提供票据与实际会话复用。
- 固定引用 Valet Gateway v0.1.0 的 OpenClaw 和 Hermes 插件，保留插件 ID、设备配对、长期凭据和现有通信协议。
- 配置提示词、CI 与打包改为读取共享源码，新增完整源码发布包，并分别记录固件和插件版本。

## v0.7.5 - 2026-11-16

- 修复自动关机后被残留待机定时器立即唤醒的问题；关机前清除定时唤醒，只保留实体按键唤醒。

## v0.7.4 - 2026-11-15

- 设备「设置」列表新增「息屏」和「关机」。各自打开一个调节页：上键把时间延长一档，中键缩短一档，档位与配置网页一致，到头的方向按键变灰。离开该页时保存并立即生效。
- 设备上保持同样的先后规则：把息屏调到晚于关机时，关机自动后移到下一个允许的档位；关机不能调到早于息屏。
- 设置列表现在有六项、显示四行，会随选中项滚动，并在页眉显示当前是第几项。

## v0.7.3 - 2026-11-15

- 新增自动关机：设备待机达到设定时间（默认 30 分钟）后进入深睡眠，按任意功能键重新启动。连接电脑 USB、按键或任何活动都会重新计时。
- 两个闲置时间可在配置网页「设备偏好」用分段滑块调整：息屏 15 秒至 10 分钟，关机 5 分钟至 2 小时或从不。关机时间总是比息屏时间晚至少 1 分钟，固件和网页两处都执行这条约束；设置通过新的 `POWERCFG` 命令和 `power-config` 能力传递。
- 首页居中：圆环、问候语、说明和电平条共用一条考虑了按键列的中轴，忙碌页面共用内容区中轴。
- OpenClaw 通话中，回复已经生成完、只是还在播放时被打断，通话不再中断。此前网关会等待语音服务无法给出的取消确认，30 秒后关闭通话；现在由插件确认这类打断。
- OpenClaw 通话说明以一行回复语言声明开头，中文通话里极短的一句话不再偶尔得到英文回复。

## v0.7.2 - 2026-11-15

- 麦克风启动后，实时语音服务报出流阶段错误时通话继续进行。设备不再关闭麦克风并空等 30 秒等待一个不会到来的恢复信号；只有连续超过五次这类错误或网关关闭会话时才结束通话。
- Hermes 插件采用相同规则：上游拒绝单个请求不再结束已建立的通话。
- OpenClaw 插件诊断为上游错误记录固定词表里的类别，不记录错误原文；设备的通话诊断新增流阶段错误计数。

## v0.7.1 - 2026-11-14

- 优化网关连接、校时与重连路径，复用可用连接和 TLS 会话，减少重复握手；响应时间仍受网络与服务商影响。
- 提问过滤录音起始噪声与过短的人声片段，未确认人声不发送；修复较长录音被网关传输大小限制拒绝的问题。
- 连续追问时保留对话窗口，录音、发送和等待回复不再反复切页；新回复自动跟随到最新内容，主动翻页时保留阅读位置。
- 等待回复加入动态提示，扩大通话文字区域，简化助手设置和重复标签，平衡首页提问／通话入口。
- 电量图标和数字使用绿色、琥珀色、红色三档；补齐标点及固定文案字形，将不支持的笔记本 emoji 显示为单色键盘符号。
- 联网后默认关闭蓝牙以释放连接内存，需要网页蓝牙配置时在设备设置手动开启；离线仍自动开启以便配网。
- 减少固件体积、抽离公共连接逻辑并精简默认测试范围；固件文件统一命名为 `agent-talk.bin`／`agent-talk-full.bin`，保留旧版本识别。
- OpenClaw 插件增加语音转写配置诊断；识别模型由网关配置，固件不内置或自动更换模型。

## v0.7.0 - 2026-11-13

- OpenClaw 与 Hermes 通话的疑似语音打断检查不再丢弃回复音频，确认前继续排除回声。
- 避免上游独立语音打断提前截断回复；回复出错及时提示，不再停留在虚假的重连状态。
- 通话连接前先绘制完整页面，避免连接期间残留上一页内容；静止页面不重复整屏刷新。
- 新增 Hermes 提问与通话，接入原生个人 Agent、工具及每台设备独立的连续会话；
  通话可按需委托任务和私人上下文。
- 设备根据认证后的后端显示 OpenClaw／Hermes 图标，与配置的助手姓名分别呈现；
  图标向内缩进，避开屏幕圆角。
- 网页新增助手时先选择后端，提供对应的中英文配置提示词，保留既有 OpenClaw 配置兼容性。
- Hermes 使用外置插件，纳入版本化下载和校验；常规核心升级不覆盖插件与设备授权。
  发布链路补齐图标许可及浏览器测试。

## v0.6.0 - 2026-11-13

- 项目更名为 AI Passport Agent，定位为个人 Agent 的随身语音终端；本版仍仅支持 OpenClaw。
- 提问与通话加入端侧人声检测，减少非语音上传与误提交；未检测到人声的提问不发送，保留已有聊天。
  轻声、短句或类人声噪声仍可能误判。
- 通话加入有界预录，语音打断结合人声确认；按键打断、静音和现有三键操作保持不变。
- 同步中英文文档、配置提示词、网页名称和社区材料，保留插件 ID、设备协议、配对及已存网络；
  原生配置链接兼容新旧名称。
- 继续通过网页配置、更新固件，发布固件与 OpenClaw 插件，并补齐语音检测器许可、专利及作者声明。

## v0.5.1 - 2026-11-12

- 修复网页审计的 ShellCheck 单词拆分检查；v0.5.0 候选未公开，保留其不可变标签。

- 配置网页成为推荐入口：电脑 USB 刷机和配置、实验性 Web Bluetooth，以及 iPhone Bluefy 蓝牙配置。
- 加入统一草稿／保存／撤销、渐进式 Wi-Fi 扫描、助手独立线路、同站点固件与 Agent 辅助网关准备。
- 改进加密蓝牙客户端接管、会话隔离回复和广播恢复，优化状态图标、电量间距与侧边按键布局。
- 移除原生客户端 CI 构建和发布下载，保留源码；Release 仅包含固件、OpenClaw 插件与完整性信息。
- 网页自动部署前检查隐私，保留已验证固件身份，删除旧 Release 后仍可识别旧版本。
- 围绕语音问答、实时通话和网页配置重写双语文档与社区材料，使用虚构演示数据。

## v0.4.2 - 2026-11-11

- macOS App／iOS App 界面、状态、错误、权限说明与接入提示词支持英文和简体中文，
  自动跟随系统偏好。设备语言独立设置；英文 Wi-Fi 扫描操作使用 Scan。
- 改进接入提示词：检查／安装兼容插件、准备专属助手与安全持久网关入口，
  检查提问／通话就绪状态，再返回受限配对信息。
- 完善双语配置、外网入口安全、可选 iOS App 热点配置和 NFC 指南，使用脱敏产品截图。
- App／插件版本对齐为 0.4.2；GitHub 发布新增标签／版本一致性检查、必需翻译资源、
  全部产物完整性校验、源码提交清单，以及草稿上传后下载核验再公开的保护。
- 渐进扫描 UI 模拟场景改为确定性运行，不依赖云端模拟器速度；
  v0.4.1 候选未通过此检查，因此从未公开发布，原标签保留。
- 本次以 App 改进为主，不代表固件协议变化、Apple 签名／公证、TestFlight 分发，
  或新增的真机音频验收。

## v0.4.0 - 2026-11-11

- 新增 iOS App 蓝牙配置端：设备侧渐进 Wi-Fi 扫描、已存网络、热点提示、配对，
  以及统一草稿／保存行为。蓝牙待机默认开启，可在设备设置中开关。
- 改进通话音频缓冲、静音／打断／挂断，提问转写回显与最近聊天显示、网络切换及联网待机。
  连接电脑 USB 时不进入待机，便于配置／维护；USB 主机不等于充电状态。
- 优化 macOS App 配置流程、设备诊断和统一保存／撤销，保留独立的仅应用区固件维护入口。
- 新增 iOS App 真机／模拟器构建门禁及模拟器 UI 测试；Release 加入白名单 iOS App 源码包
  和模拟器预览，不分发已签名 IPA、不上传 TestFlight、不包含 Apple 签名凭据。
  macOS App／iOS App 营销版本与网关插件更新到 0.4.0。
- 重写双语产品 README，加入固件、macOS App、iOS App 演示数据截图及日常配置指南，
  并记录实测有效的 NFC 热点自动化技巧；网络与入口示例仅使用演示数据。
- OpenClaw 插件测试基线仍为 2026.10.5。构建和模拟器测试不代表真实蓝牙／热点、音质或续航验收。

## v0.3.1 - 2026-11-08

- 首次独立发布 AI Passport OpenClaw 源码：通话／提问固件、macOS App USB 配置及刷机工具、独立原生 OpenClaw 插件。
- 添加通用局域网、Cloudflare Tunnel 和 SakuraFrp／TLS 配置指南，不分发私人部署地址或凭据。
- 添加标签触发的固件／插件／通用 macOS App 发布、内置固件检查、秘密扫描和主机／构建门禁。macOS App 产物为 ad-hoc 签名，未经 Apple 公证；真机验收与 CI 分开。

## 上游开发记录

以下记录早于本独立产品发布，仅作为上游背景保留，不是本产品的发行历史。

- 加入厂家为优特利 520mAh 电芯生成的 80 字节 CW2017 profile，并实现内容与更新标志检查、写入后校验、规定的重启时序以及有上限的 SOC 就绪等待。

- 扩充环境引导文档：新增乐鑫 Git 服务镜像（`git.espressif.com.cn`）作为中国大陆首选线路，覆盖 ESP-IDF v5.5.3 及其子模块；补充子模块长等待/超时处理、原地修复，以及 `esp32-wifi-lib` 等大仓的按钉死 commit 浅取；提示按仓库残留的 Jihulab `insteadOf` 旧配置；并把官方离线 release 压缩包加入兜底方案（经验来自 `esp-mosaico/esp-mosaico-vibe`）。

- 按功能域整理文档并采用双入口：根目录 `AGENTS.md` 变为薄路由（只保留硬约束与任务路由），详细的 AI 开发工作流下沉到 `docs/development/ai-guide.md`，`agent-guide.md` 并入其中。为 `docs/development/` 增加二级分区（`engineering/`、`ci/`、`release/`），把 `plays/` 应用档案与 `experiences/` 移入带专属 README 的 `docs/reference/` 参考区；删除 `docs/software-design/`（空脚手架）；把 `assets/{fonts,images,music}/README` 三个叶子 README 并入 `assets/` README；把 `project-completion` 的六个子文档压平为单文件；并把每个目录统一为单一 README，消除所有 `INDEX` 文件与一处重复经验索引。所有交叉引用与文献链接已更新；未丢弃任何内容。

- 删除位于 `0x700000` 的旧 app/test 分区，以及相关的 bootloader、校验和
  文档要求；固定的 `cardid` 保护分区及其 CI 校验保持不变。
- 规定多应用发布的 Release 标题约定：tag 按 `v<版本>-<应用名>`（如 `v0.1.0-voice-keychain`）命名，让 Release 标题同时带版本与应用名；发布成功后核对标题，保证一眼扫 Release 列表就能区分是哪个应用。
- 新增发布后收尾流程：`issue-suggestions` skill 用于把用户反馈作为 issue 提交到上游项目；`experience-pr` skill 用于把可复用的开发经验作为文档 PR 提交；新增 `docs/experiences/` 目录保存单条经验文件；并配套 `project-completion`、`file-issues` 与经验索引文档。
- 精简仓库根目录：将 GitHub 可识别的社区治理文档迁入 `.github/`，将变更记录迁入 `docs/`，同步全部引用，并在仓库检查中加入根目录文档白名单。
- 全仓库文档语言规范：所有维护中的 Markdown 默认 `.md` 文件使用英文，简体中文使用配对的 `.zh_CN.md`，双方提供语言切换；静态检查会阻止缺失配对、缺失切换链接或英文默认页混入中文正文。
- AI 开发流程一期：精简按任务加载的上下文入口，统一本地/CI 验证脚本，新增 PR 自动构建与模板，并提交依赖锁文件以提高构建可复现性。
- PR 审查修复：GitHub Actions 固定到完整 commit SHA，构建与发布 job 按最小权限拆分，同步 checkout 关闭凭证持久化；补充 Feature Request / Usage Question issue 表单；启用并修正私密安全报告兜底说明；清理 README 路径、CI 触发条件与历史分支描述漂移。
- 语言规范变更：commit 标题、PR 标题与 body 由"默认中文"改为**使用英文**（`docs/contribution/commit-and-pr.md` 更新）；中文写作规范（全角标点）适用范围剔除 PR/MR 描述（`doc-conventions.md` 更新）。
- CI 构建改造：`build-firmware.yml` 显式传入 `SDKCONFIG_DEFAULTS=sdkconfig.defaults` 再 `idf.py build`，由 defaults 启用自定义分区表（`CONFIG_PARTITION_TABLE_CUSTOM=y`，文件名为 `partitions.csv`）；`CONFIG_ESPTOOLPY_HEADER_FLASHSIZE_UPDATE` 改为 `n`，再用 `idf.py merge-bin -o build/agent-talk-full.bin` 合并可直刷完整固件；产物精简为仅 full.bin；`actions/cache` 升级到 v5 以消除 GitHub Actions Node.js 20 弃用警告；CI 文档同步更新。
- 合并上游 PR #6（wireless-low-power-demos）以解决 PR #4 冲突：引入无线/低功耗 demo（`main/demo_wifi.c`、`demo_ble.c`、`demo_radio.c`、`demo_low_power.c`）、`partitions.csv`（NVS/PHY/3 MB factory-app 分区）、`main/CMakeLists.txt`/`main.c`/`demo.h`/`sdkconfig.defaults` 更新；同步硬件指南的 Wi-Fi/BLE/低功耗章节；README 能力契约表补充 Wi-Fi/Bluetooth LE/Low power 三项（中英双语）。
- 提交规范补充：`docs/contribution/commit-and-pr.md` 明确 PR 标题与 commit 标题使用相同的 Conventional Commit 格式和英文祈使句，不用名词短语当标题。
- CI 与文档清理：`sync-main.yml` 移除 `test_mode` 残留模板注释；`docs/development/coding-conventions.md` 将「Redis TTL」条目泛化为「缓存组件」条目（当前固件无 TTL 约束需求，消除从模板带入的无关约定）。
- 补充通用规范（借鉴 Shinku）：`docs/contribution/doc-conventions.md` 新增中文全角标点规范（正文 `，`；`（`）`，代码/命令/路径保留英文原样）、凭证不入仓规范（token/密钥/私钥绝不入仓，提交前 git diff 扫描敏感前缀）、文件删除安全规范（删除走系统回收站，不用 rm -rf/git clean -fd）。
- 代码注释规范强化：`docs/development/coding-conventions.md` 补充完善注释要求——函数说明（用途/参数/返回值/副作用/线程上下文/内存所有权/初始化顺序）、变量说明（语义/取值范围/生命周期/同步要求）、逻辑注释（状态机/时序/寄存器/魔数依据），覆盖范围宁多勿少，中文注释保留英文技术术语。
- 文档去 AI 化：`docs/README.md` / `docs/README.zh_CN.md` 移除 AI 专属章节（Entry point、Source-of-truth、提需求格式、BSP 边界、Runtime invariants、验收交付格式、构建命令），README 只保留给人看的项目介绍、硬件能力契约、demo 案例与项目结构；构建命令章节删除（与 `docs/development/build-and-test.md` 重复）。
- 新增 `docs/development/agent-guide.md`：集中承载"AI 如何在本仓库工作"（上下文建立顺序、事实来源优先级、提需求格式、BSP 边界、运行时规则、交付格式），并链接 build-and-test 与硬件指南，不重复构建命令与验收矩阵。
- 同步更新索引：`AGENTS.md` 规则索引新增 agent-guide 条目；`docs/INDEX.md` 与 `docs/development/README.md` 新增 agent-guide 索引行。
- 文档补充：`docs/fork-guide.md` 说明「为什么根目录不放置 README」——根目录 README 预留给 fork 开发者自行放置（上游留空），fork 后可将自己的内容写入根目录 `README.md` 介绍 fork 后的项目；GitHub 显示优先级（根 README > docs/README.md）契合该预留意图。
- 分支合并：创建 `main-update` 分支（基于与上游一致的 main），将 `feature/repo-structure`、`ci/build-firmware`、`ci/sync-main` 三个分支合并进来，统一 docs 结构（CI 文档归入 `docs/development/`，workflow 文件随 ci 分支引入 `.github/workflows/`）；解决 development/software-design README 的 add/add 冲突。
- 合并后审查修复：`docs/INDEX.md` 补充 CI 文档索引；`docs/fork-guide.md` 修正 workflow 引用为 `.github/workflows/sync-main.yml`；`docs/README` 双语项目结构块补充 `.github/workflows/` 与 CI 文档说明。
- ci 分支 CI 文档路径调整：`ci/build-firmware` 的 `docs/software-design/CI-build-and-release.md` 与 `ci/sync-main` 的 `docs/software-design/CI-sync-main.md` 均移入各分支的 `docs/development/`（CI 属工程规范）；`docs/software-design/README.md` 保留为软件设计索引；feature 分支的 software-design 索引同步更新引用。
- fork 补充文档目录迁移：`assets/docs/` 移至 `docs/assets/`（文档素材归入 docs/ 更合理），新增 `docs/assets/.gitkeep` 空目录占位；同步更新 AGENTS.md / INDEX / doc-conventions / fork-guide 的路径引用。
- 文档结构调整：根目录不再放 README——上游英文 README 移入 `docs/README.md`、中文移入 `docs/README.zh_CN.md`（GitHub 从 docs/ 识别主 README）；原 `docs/README.md` 根总索引更名为 `docs/INDEX.md`；同步更新 AGENTS.md / CONTRIBUTING / SUPPORT / fork-guide / doc-conventions 的路径引用。
- 初始化项目文档：新增 `AGENTS.md`、`CLAUDE.md` 和 `CHANGELOG.md`。
- 仓库结构规整：上游英文 `README.md` 更名为 `README.en_US.md`，保留 `README.zh_CN.md`。
- 新增目录骨架：`docs/`（software-design / hardware-design）、`assets/`（fonts / images / music，各含 `README.md`）、`skills/`。
- 将上游硬件开发指南归位到 `docs/hardware-design/AI_HARDWARE_DEVELOPMENT_GUIDE.md`。
- 文档规范：子目录 readme 统一为大写 `README.md`；补充 fork 用户约定（main 只动根 README）。
- 扩展 fork 用户约定：`main` 分支允许修改根目录 `README.md` 和 `assets/docs/`（README 不足以说明项目时存放补充文档与素材）。
- 新增 `assets/docs/` 目录约定：上游 main 只保留空目录 `.gitkeep`，内容文件仅存在于 fork；使用方法规范写入 AGENTS.md「给 fork 用户」约定。
- CI 文档迁移：`docs/software-design/CI.md` 从本分支移除，迁至 `ci/build-firmware` 分支并改名为 `docs/software-design/CI-build-and-release.md`。
- 补充 `main` 分支策略说明：解释 `main` 保持干净的两大原因（与上游同步无冲突 + 多小项目按分支整理）；例外——执意 main 开发需停用 CI 自动同步；提醒 fork 用户默认 action 关闭需手动启用（此条为整个 CI 的通用要求，统一写入 AGENTS.md）。
- 文档拆分：将 `AGENTS.md` 按主题拆为公共文档——新增 `docs/contribution/`（doc-conventions.md、commit-and-pr.md）与 `docs/development/`（build-and-test.md、coding-conventions.md），新增 `docs/fork-guide.md`；`AGENTS.md` 精简为简介 + 项目概述 + 必读文档索引。
- 同步更新索引：`docs/software-design/README.md`、`README.en_US.md` / `README.zh_CN.md` 的 `docs/` 目录说明。
- 参考 cindy 仓库文档组织完善索引：新增 `docs/README.md` 根总索引；AGENTS.md 规则索引按触发场景改写（附触发条件）；`docs/contribution/` 与 `docs/development/` 的 README 补充收录标准。
- 引入社区治理文档（参照 cindy 改写，放仓库根目录）：新增 `CONTRIBUTING.md` / `.zh_CN.md`（贡献指南，针对 ESP-IDF/AI agent/fork 场景改写）、`CODE_OF_CONDUCT.md` / `.zh_CN.md`（贡献者公约）、`SECURITY.md` / `.zh_CN.md`（安全报告流程）、`SUPPORT.md` / `.zh_CN.md`（支持渠道）；AGENTS.md 与 docs/README.md 同步引用。
