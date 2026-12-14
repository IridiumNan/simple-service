# Quiz

**背景**

ubuntu服务器信息:

ip地址 192.168.1.3
用户名 demo
密码 123456

- 哪个命令可以成功登录服务器？

`ssh demo@192.168.1.3`

- ftp 服务对应的端口号是多少？

21 号

- windows 文件资源管理器如何远程连接 ftp 服务器(无身份登录)？

输入 `ftp://192.168.1.3/` 然后回车

- windows 文件资源管理器如何使用 demo 用户远程连接 ftp服务器？

输入 `ftp://demo@192.168.1.3` 然后回车

- 匿名登录的用户是否可以向 `upload` 目录上传文件？ `public` 呢？

upload 可以
public 无权限

- filezilla当中的四个选项连线

host -> 192.168.1.3
user -> demo
password -> 123456
port -> 21 / 留空
