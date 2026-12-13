# Nginx 静态网页部署实战

## 核心步骤

- apt 安装 nginx

```sh
sudo apt install nginx -y
```

- 查看状态并启动

```sh
sudo systemctl status nginx

sudo systemctl start nginx
```

- 在服务端使用 127.0.0.1 进行访问测试

```sh
ping 127.0.0.1

# http 默认端口 80
ncat -w1 -vz 127.0.0.1 80

# curl 访问
curl http://127.0.0.1:80/
```

- 在客户端进行访问测试

将上面在本机进行测试的ip地址换成服务端ip即可

> [!NOTE]
> 这里从 ncat 步骤开始就会访问失败  
> 因为`ufw`还没有开放80端口

- 使用 `ufw` 开放端口

```sh
sudo ufw allow 80
```

- 客户端访问测试

重新访问

测试完成之后可以直接**打开浏览器**进行访问

- 下载自己的资源到 `/var/www/html` 当中

下载百度的首页

```sh
sudo curl https://www.baidu.com -o /var/www/html/baidu.html
```

下载提供的静态测试页面

```sh
# 首先创建 quiz 目录
sudo mkdir /var/www/html/quiz/

# 然后下载对应的html文件
sudo curl -fsSL https://gitee.com/cai-zixiang_hainan/simple-service/raw/main/class6-nginx-static/index.html -o /var/www/html/quiz/index.html
```

- 客户端访问并自测quiz进行复盘

访问 <http://服务器ip/baidu.html>
访问 <http://服务器ip/quiz/>

---

## 进阶操作

- 修改监听端口为 8080

```nginx
# Default server configuration
#
server {
    listen 80 default_server;
    listen [::]:80 default_server;
    ...
}
```

listen 80 修改为 listen 8080

```nginx
# Default server configuration
#
server {
    listen 8080 default_server;
    listen [::]:8080 default_server;
    ...
}
```

- nginx重载

```sh
# 先检查语法
sudo nginx -t

# 进行热重载
sudo nginx -s reload
```

- 进行服务端内部访问测试

```sh
curl http://127.0.0.1:8080/
```

- 开放 8080 端口

```sh
sudo ufw allow 8080
```

- 客户端在浏览器上分别访问 80 和 8080 端口查看效果
