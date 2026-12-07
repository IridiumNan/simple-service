# Network Tools

## 速查总览

排查服务连通性时，通常按「主机 → 端口 → 应用」的顺序逐层定位：

| 工具 | 排查层级 | 核心作用 | 常用命令 | 正常标志 |
| :--- | :--- | :--- | :--- | :--- |
| `ping` | 网络层 | 主机通不通 | `ping <IP或域名>` | `0% packet loss`，有 `time=` 回复 |
| `ncat` | 传输层 | 端口开没开 | `ncat -w1 -vz <IP或域名> <端口>` | `Connected to ...` |
| `curl` | 应用层 | HTTP 响应正不正常 | `curl http://<IP>:<端口>` | `HTTP/1.1 200 OK` |

## Ping

`ping` 命令的核心作用是测试与目标主机的网络连通性，即是否可以通过网络访问到目标主机。

而在网络当中，使用 **ip地址** 来标识主机。

因而想要使用 ping 命令， 我们必须要先学会获取 **ip地址或可以解析出ip地址的域名**

使用下面的命令获取 ip地址

### 查看 IP 地址

- windows

```sh
ipconfig
```

参考输出:

```text
...
   Link-local IPv6 Address . . . . . : fe80::d8e5:19b0:1a31:6fa9%9
   IPv4 Address. . . . . . . . . . . : 192.168.122.5
   Subnet Mask . . . . . . . . . . . : 255.255.255.0
   Default Gateway . . . . . . . . . : 192.168.122.1
```

其中 Ipv4 就是常用的ip地址，在这里就是 192.168.122.5

- linux

```sh
ip a
```

参考输出：

```text
1: lo: <LOOPBACK,UP,LOWER_UP> mtu 65536 qdisc noqueue state UNKNOWN group default qlen 1000
    link/loopback 00:00:00:00:00:00 brd 00:00:00:00:00:00
<<注意这个 inet 行>>
    inet 127.0.0.1/8 scope host lo
       valid_lft forever preferred_lft forever
    inet6 ::1/128 scope host noprefixroute 
       valid_lft forever preferred_lft forever
2: enp1s0: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc fq_codel state UP group default qlen 1000
    link/ether 52:54:00:13:35:77 brd ff:ff:ff:ff:ff:ff
    altname enx525400133577
<<注意这个 inet 行>>
    inet 192.168.122.2/24 brd 192.168.122.255 scope global enp1s0
       valid_lft forever preferred_lft forever
    inet6 fe80::5054:ff:fe13:3577/64 scope link proto kernel_ll 
       valid_lft forever preferred_lft forever
```

找到其中 inet 的行， 我们看到有一个 127.0.0.1/8 以及 192.168.122.2/24, 这两个都是这个主机的ipv4地址。

后面的 /数字 代表子网掩码， 这里不展开介绍， 感兴趣的可以自行查阅资料[wikipedia subnet 资料](https://en.wikipedia.org/wiki/Subnet)

也就是说使用的时候只需要 指定 127.0.0.1 或者 192.168.122.2 这两个ip地址就行。

> [!NOTE]
> 需要注意的是，只有在本机当中访问 127.0.0.1 才能找到这个机器
> 其他的主机也有 127.0.0.1 用于指向自己

### 使用 Ping 命令

**核心用法**

```sh
ping ip地址
```

尝试本地回环的ip地址

> 如果操作系统没有问题的话一定会成功

```sh
ping 127.0.0.1
```

尝试 ping google 的 dns服务器

```sh
ping 8.8.8.8
```

我们也可以直接使用域名，尝试跟某个网址的连通性

```sh
ping baidu.com
```

**输出分析**

域名会自动被解析成ip地址， 所以我们会看到这样的结果

```sh
# PING baidu.com (111.63.65.103) 56(84) bytes of data.
# 64 bytes from 111.63.65.103: icmp_seq=1 ttl=47 time=51.1 ms
# 64 bytes from 111.63.65.103: icmp_seq=2 ttl=47 time=51.3 ms
# 64 bytes from 111.63.65.103: icmp_seq=3 ttl=47 time=51.3 ms
# 64 bytes from 111.63.65.103: icmp_seq=4 ttl=47 time=51.3 ms
#
# --- baidu.com ping statistics ---
# 4 packets transmitted, 4 received, 0% packet loss, time 3006ms
# rtt min/avg/max/mdev = 51.085/51.250/51.320/0.096 ms
```

这种输出是正常的， 表示目标主机可访问

如果我们断网了或者路由有问题导致没有办法访问到目标主机，就会出现 timeout 或者 packet loss

```sh
# PING 8.8.8.8 (8.8.8.8) 56(84) bytes of data.
# From 192.168.122.1 icmp_seq=1 Destination Net Unreachable
# From 192.168.122.1 icmp_seq=2 Destination Net Unreachable
# From 192.168.122.1 icmp_seq=3 Destination Net Unreachable
# From 192.168.122.1 icmp_seq=4 Destination Net Unreachable
# ^C
# --- 8.8.8.8 ping statistics ---
# 4 packets transmitted, 0 received, +4 errors, 100% packet loss, time 3051ms
```

或者直接显示网络不可用

```sh
# ping: connect: Network is unreachable
```

总之， 如果有 类似 From xxx 的输出， 查看 packet loss 的百分比即可分辨主机是否可达

> [!NOTE]
> 在 Linux 系统下， ping 会一直发包， 我们可以使用 `-c 发送次数来指定`
> 比如 `ping -c 4 8.8.8.8` 只发四个包而不是无限发
> 也可以使用 ctrl c 停止发包

---

## Ncat

> [!NOTE]
> ubuntu 下使用 `sudo apt install ncat -y` 安装
> windows 下使用 `winget install Nmap` 安装

我们主要用 `ncat` 测试端口连通性的功能。

在客户端上使用 ncat 命令可以测试服务端的某个端口是否打开。

所以这个过程中我们会使用到两个服务的信息： **ip地址 以及 端口号**

**核心用法**

```sh
ncat -w1 -vz ip地址 端口号
```

比如

```sh
ncat -w1 -vz 8.8.8.8 53
```

- 这里的 `-w1` 代表如果1s之内没有回复则超时退出
- `-vz` 表示打印连接信息，不发送数据

如果不加 vz 的话我们会建立一个持久的 连接，但是我们的主要目的是测试端口， 所以使用一般来说都要使用这些 flag 选项

当然也可以使用域名来代替 ip 地址

```sh
ncat -w1 -vz baidu.com 443
```

**输出分析**
参考输出：
如果成功的话会显示 Connected

```sh
ncat -w1 -vz baidu.com 443
# Ncat: Version 7.92 ( https://nmap.org/ncat )
# Ncat: Connected to 111.63.65.247:443.
# Ncat: 0 bytes sent, 0 bytes received in 0.12 seconds.
```

如果端口没有开放会显示 `refused`

```sh
# Ncat: Version 7.92 ( https://nmap.org/ncat )
# Ncat: Connection refused.
```

如果无法访问到主机，大部分时候会直接超时，这也是我们设置 `-w1` 的原因

```sh
# Ncat: Version 7.92 ( https://nmap.org/ncat )
# Ncat: TIMEOUT.
```

---

## Curl

平常我们在浏览器访问网站， 返回的内容渲染成人可以直接看的内容。

而curl工具则是直接发送请求， 返回原始的 html 数据或者其他格式的数据。

它轻量高效， 可以对目标的网址进行快速的测试， 特别是在进行http类的网络调试的时候， 经常使用到。

**核心用法**

```sh
curl http://<ip地址>:<端口号>
```

比如

```sh
curl http://127.0.0.1:8080/

# curl https://www.baidu.com:443/
```

有时我们需要知道状态码或者超时状况等进行调试， 这个时候 `-v` 参数就是非常好用的， v 表示 verbose, 会打印更多的详细信息

```sh
curl -v https://www.baidu.com
```

有时候我们希望就获取的文件资源或者二进制资源直接保存成文件， 这个时候用到 `-o` 参数

```sh
curl https://www.baidu.com -o index.html
```

`-o <file>` 表示把接收到的资源保存到 目标file当中， 在这个例子里面就是 保存到 `index.html` 当中

我们同样可以指定超时的时间以免无法连接到目标主机的时候命令卡住

```sh
# 指定超时时间为 1s
curl --connect-timeout 1 -v https://www.baidu.com
```

**输出分析**

实际的输出有点多， 我这里只分析重点的部分

```sh

# * Host www.baidu.com:443 was resolved.
# * using HTTP/1.x
# ....
# > GET / HTTP/1.1
# > Host: www.baidu.com
# > User-Agent: curl/8.23.0
# > Accept: */*
# > 
# * Request completely sent off
# < HTTP/1.1 200 OK
# < Date: Mon, 07 Dec 2026 12:00:39 GMT
# < 
# <!DOCTYPE html>
# <!--STATUS OK--><html> ...
# </script> <a href=//www.baidu.com/more/ name=tj_briicon class=bri style="display: block;">更多产品</a> </div> </div> </div> <div id=ftCon> <div id=ftConw> <p id=lh> <a href=http://home.baidu.com>关于百度</a> ...
# * Connection #0 to host www.baidu.com:443 left intact
```

我们看到返回百度网页当中的文字， 这里的 `<!DOCTYPE html>` 表示返回的是 html格式。

HTTP/1.1 200 OK 表示这次请求的内容顺利返回， 状态码 200 表示 OK

如果访问失败， 则可能会超时而卡住， 这个时候按 ctrl 和 c 可以停止

端口没有正常开放的话， 会显示

```sh
# curl: (7) Failed to connect to 127.0.0.1:123 after 0 ms: Could not connect to server
```
