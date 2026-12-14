# Vsftpd 配置

- 安装

```sh
sudo apt install vsftpd -y
```

- 查看状态并设置为启动

```sh
sudo systemctl status vsftpd

sudo systemctl enable --now vsftpd
```

- 放行ftp端口 21

```sh
sudo ufw allow 21
```

- 配置目录

`public` 为管理员管理的只读目录

`upload` 所有人可以修改

```sh
sudo mkdir -p /srv/ftp/public /srv/ftp/upload

# 根目录必须不可写，否则 vsftpd 会拒绝登录
sudo chown root:root /srv/ftp
sudo chmod 555 /srv/ftp

# 只读目录：所有人可浏览和下载，仅服务器管理员可修改
sudo chown root:root /srv/ftp/public
sudo chmod 755 /srv/ftp/public

# 读写目录：所有人均可上传、下载、新建和删除
sudo chmod 777 /srv/ftp/upload
```

- 修改配置文件

在 `/etc/vsftpd.conf` 末尾添加

```ini
# 支持被动模式
pasv_enable=YES
pasv_min_port=40000
pasv_max_port=40100

# 1. 同时允许匿名与本地用户登录，并统一指向 /srv/ftp
anonymous_enable=YES
no_anon_password=YES
local_enable=YES
anon_root=/srv/ftp
local_root=/srv/ftp
chroot_local_user=YES

# 2. 开启写入权限（仅在文件系统权限允许的 upload 目录生效）
write_enable=YES
anon_upload_enable=YES
anon_mkdir_write_enable=YES
anon_other_write_enable=YES

# 3. 关键设置：让新上传的文件默认对所有人可读（默认 077 会导致其他人无法下载）
anon_umask=022
local_umask=022
```

- 开启对应的高位端口

```sh
sudo ufw allow 40000:40100/tcp
```

- 重启服务

```sh
sudo systemctl restart vsftpd
```

- 客户端访问并测试

- 尝试使用 ftp 命令行进行连接

```sh
ftp 服务端ip地址

# 之后输入用户名和密码
```

- 使用windows自带文件资源管理器访问
  `ftp://用户名@ip地址/`

- 使用 filezilla 访问

当前 `public` 目录只能使用 root 用户进行读写， 可以根据需要把对应的权限转移给你登录所使用的普通用户

```sh
sudo chown -R 你的用户名 /srv/ftp/public
```

这样再次指定用户登录之后，我们就可以直接往ftp的public目录里面读写文件

## 复盘和总结

使用 curl 下载到上节课部署的 `/var/www/html/quiz/` 目录当中

```sh
sudo curl -fsSL  https://gitee.com/cai-zixiang_hainan/simple-service/raw/main/class7-file-server/index.html -o /var/www/html/quiz/class7.html
```

然后打开浏览器访问网页 `http://服务器ip:8080/quiz/class7.html` 进行作答

也可以直接访问 [quiz.md](./quiz.md) 查看静态内容
