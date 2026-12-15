# DSH Deploy

- 安装nodejs

```sh
sudo apt install nodejs npm -y
```

- 配置npm镜像

```sh

npm config set registry https://registry.npmmirror.com/
```

- 启动

```sh
npx @deepseek-ai/dsh web --no-open
```

- 在客户端进行ssh 端口转发

> [!NOTE]
> 这里不需要放行端口

```sh
ssh -L localhost:3080:localhost:3080 用户名@服务器ip地址
```
