# fzm-waifutoday

<p align="center">
  <a href="https://github.com/MeowAndy/fzm-waifutoday"><img src="./ICON.png" width="160" alt="TodayWaifu ICON"></a>
</p>

<h1 align="center">fzm-waifutoday</h1>
<h4 align="center">✨ 基于 GsCore 框架的多游戏「今日老婆」娱乐插件 ✨</h4>

<p align="center">基于 TodayWaifu v1.0.2 · 支持自建图库</p>

本项目基于 [TodayWaifu 的 3d41b45b 版本](https://github.com/MeowAndy/TodayWaifu/tree/3d41b45b0987a111de13b8275ac6df6b40aa9b23) 修改，保留原作者署名与 [原许可证](LICENSE)。仓库名为 `fzm-waifutoday`，GsCore 插件名和安装目录仍为 `TodayWaifu`。仅包含插件，不含图库服务器、角色图片或访问令牌。

<div align="center">
  <a href="https://github.com/Genshin-bots/gsuid_core">早柚核心</a> &nbsp;·&nbsp;
  <a href="https://blog.xlinxc.cn/posts/botplugin/todaywaifu-plugin-intro">详细文档</a> &nbsp;·&nbsp;
  <a href="https://qm.qq.com/q/FZilW5Ehmm">交流Q群</a> &nbsp;·&nbsp;
  <a href="https://github.com/MeowAndy/fzm-waifutoday/issues">问题反馈</a>
</div>


<br/>

> 详细配置与使用指南请查阅：[TodayWaifu 完整使用指南与配置手册](https://blog.xlinxc.cn/posts/botplugin/todaywaifu-plugin-intro)

<br/>

## 丨安装提醒

> 本插件是 [早柚核心 (gsuid_core)](https://github.com/Genshin-bots/gsuid_core) 的扩展插件，须先完成 GsCore 框架部署方可使用。首次安装后需重启 GsCore 才能完全生效

> [!TIP]
> 插件正在快速迭代新功能，使用中如遇问题或有改进建议，欢迎反馈。 [Issue](https://github.com/MeowAndy/fzm-waifutoday/issues)，或加入[交流群](https://qm.qq.com/q/FZilW5Ehmm)讨论。

<br/>

## 丨安装步骤

- 前提：已部署 [gsuid_core](https://github.com/Genshin-bots/gsuid_core)。
- 将本仓库克隆至 GsCore 插件目录，随后重启：

```bash
cd gsuid_core/gsuid_core/plugins
git clone https://github.com/MeowAndy/fzm-waifutoday.git TodayWaifu
```

私有仓库需要先登录有读取权限的 GitHub 账号。已有 `TodayWaifu` 目录时，请先备份并移出插件目录，避免同时加载两份。插件商店中的同名插件不一定是本修改版。

重启 GsCore 后，框架会按 `pyproject.toml` 安装插件依赖，包括 Markdown 与素材上传所用的 [qqbot-md-sdk](https://github.com/MimoKit/qgbot)。

## 丨快速上手

安装完成后，在聊天窗口发送以下指令即可获取完整的可视化帮助图：

```text
今日老婆帮助
```

本仓库不包含角色图片。首次安装使用 `local` 时，请将角色图片放入插件的 data 目录
（可在 `DailyWifeCustomRolePilePath` 配置自己的角色图片目录）；没有本地图片时，可将对应来源改为
`gallery`，并填写下方的图库访问令牌。

### 自建图库配置

本插件不强制绑定官方图库。部署兼容服务后，在 GsCore 控制台设置 `DailyWifeGalleryMode=custom`，再把 `DailyWifeApiUrl` 填为自建站的 `https://你的域名/v1`（也接受站点根地址），并把自建站「插件令牌」生成的值填入 `DailyWifeGalleryToken`。自建服务需要兼容 `/api/xwuid/roles`、`/loli`、`/shota`、`/api/pgr/roles`，并让列表返回的图片 URL 可由机器人访问；插件会在同一图库主机上发送 `X-Gallery-Token`。

`custom` 模式下地址无效或为空不会回退官方站；`compat` 模式保留旧版官方默认行为。请使用 HTTPS，避免把令牌放在公网明文连接中。

| GSCore 设置 | 使用自建图库时的值 |
| --- | --- |
| `DailyWifeImageSource`、`DailyLoliImageSource`、`DailyWifePgrImageSource` | `gallery`（鸣潮老婆与老公共用第一项，正太只走远程） |
| `DailyWifeHusbandEnabled`、`DailyLoliEnabled`、`DailyShotaEnabled`、`DailyWifePgrEnabled` | 开启 |
| `DailyWifeApiNoR18` | 建议开启，战双不追加过滤后缀 |

先清空旧令牌，再切换站点并填入新令牌。保存并重载插件。图库服务的 `GALLERY_ORIGIN` 填机器人能访问的站点地址（不带 `/v1`），协议、主机、端口须与插件一致。自建模式拒绝跨站链接和跨站跳转。允许通过本机隧道使用 `http://127.0.0.1:18731`，机器人在另一台机器或容器中时，回环地址指向机器人所在环境。切换站点不会清除已保存的当天抽取记录，旧站记录可等下一周期刷新。

### 官方图库访问令牌（仅使用官方站时需要）

图库的**列表接口与图片本身均要求鉴权**，必须在控制台填写
`DailyWifeGalleryToken`，否则拉取列表和下载图片都会返回 403。

令牌请进 QQ 交流群 [1041664919](https://qm.qq.com/q/FZilW5Ehmm) 获取，
或前往 [今日老婆令牌控制台](https://twf.xlinxc.cn) 自助申请；留空则不携带令牌。无论通过哪种方式申请，
均需加入该交流群，未加群者不予审核。

> [!WARNING]
> 远程图库模式会从线上接口拉取并发送图片。部分图片可能存在风控风险，请自行评估是否启用；因使用远程图库产生的任何风险由部署者自行承担。

<br/>
