# ssh 操作手册

- 在服务端使用 `apt` 安装 `openssh-server`

```sh
sudo apt install openssh-server -y
```

- 查看状态并 enable

```sh
sudo systemctl status sshd

sudo systemctl enable sshd
```

- 使用 ufw 放行 22 端口

```sh
sudo ufw allow 22
```

- 查看服务器ip地址

```sh
ip a
```

- 在客户端进行连通性测试

```sh
ping 服务器ip地址

ncat -w1 -vz 服务器ip地址 22
```

- 进行最终的连接

```sh
ssh 用户名@服务器ip地址
```

之后需要输入yes回车，最后输入密码登录
