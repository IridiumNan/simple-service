# Service Enable-Visit Process

## Target

- 使用默认配置来部署 ssh 服务端分为几步？ 分别是什么？

1. 使用 apt 安装程序
2. 使用 systemct 查看状态 (安装之后会默认自启动)
3. ufw 放行 22 端口
4. 查看 ip 地址并尝试在客户端进行测试
5. 进行正式 ssh 连接

- apt 安装的包名叫做什么？

openssh-server

- 使用 systemctl 查看状态的命令是什么？

```sh
sudo systemctl status sshd
```

- 如何使用 ufw 命令放行 22 端口？

```sh
sudo ufw allow 22
```

- 如何测试目标服务器的连通性以及端口的连通性？

```sh
ping 服务器ip地址

ncat -w1 -vz 服务器ip地址 22
```

- ssh 连接的命令是什么？

```sh
ssh 用户名@服务器ip地址
```

---
