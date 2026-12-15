# simple-service

一套关于 **服务部署** 的教学内容仓库：以理论和实操结合的方式，带大家从零跑通「把一台机器变成服务器，并让客户端访问其中的服务」的完整流程。

内容面向已能独立安装虚拟机、对 Linux 命令行有基本了解的人。不展开庞杂的网络理论，只聚焦部署环节真正用得到的那部分（主要是网络层与传输层的知识点）：IP、端口、协议、防火墙和 `systemd` 服务管理。

## 能学到什么

- 服务端部署服务的一般流程：下载服务软件或代码 → 启动并监听端口 → 放行目标端口 → 在本机访问测试
- 客户端访问服务需要哪些信息：IP、端口号、协议
- 如何开启、关闭服务，以及如何检查服务状态
- 部署过程中出问题时如何排查

## 章节目录

**前期准备**

- [class0-introduce](./class0-introduce/outline.md) — 系列介绍
- [class1-overview](./class1-overview/outline.md) — 网络交互流程分析
- [class2-network-tools](./class2-network-tools/operate.md) — `ping` / `ncat` / `curl` 网络工具使用
- [class3-virtual-machine-install](./class3-virtual-machine-install/operate.md) — Ubuntu Server 虚拟机安装
- [class4-server-deploy-process](./class4-server-deploy-process/outline.md) — 服务端部署流程

**核心实操**

- [class5-ssh-connect](./class5-ssh-connect/operate.md) — SSH 远程连接服务器
- [class6-nginx-static](./class6-nginx-static/operate.md) — Nginx 静态网页
- [class7-file-server](./class7-file-server/operate.md) — 文件传输服务（vsftpd + FileZilla）

**扩展部分**

- [class8-port-forward](./class8-port-forward/outline.md) — SSH、socat 端口转发
- [class9-gitea-deploy](./class9-gitea-deploy/operate.md) — Gitea 部署
- [class10-dsh-deploy](./class10-dsh-deploy/operate.md) — DeepSeek Harness 服务器部署

## 仓库结构

每一章一个 `classN-名字/` 目录。目前各章内容以 Markdown 大纲为主，PPT 与操作文档会随章节推进陆续补充：

```
classN-xxx/
├── operate.md # 操作文档
├── outline.md  # 大纲和讲稿
└── demo.pptx   # ppt
```

大纲中使用了简单的标记区分内容用途：`S`（Script，口播稿，不写进 PPT）、`D`（Display，PPT 上展示的内容）、`T`（Think，只用于思考，不说不写）。

## 使用说明

本仓库内容作为参考资料与公开分享使用，欢迎按需取用、在自己的机器上复现。各章仍在陆续补充，已有大纲的章节见上方链接，暂未标注链接的章节目录目前为空。

## 许可证

本仓库按内容类型分别授权：

- 文档、大纲与 PPT 内容：[CC BY 4.0](LICENSE) —— 可自由复制、改编甚至商用，只需署名
- 代码与配置示例：[MIT](LICENSE-code)

引用第三方图片、截图、字体的部分不在此授权范围内，权利归各自原作者所有。
