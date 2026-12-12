# HDMI7 V1.0

!!! info "Bigtreetech WiKi NEO"
    此界面已迁移到 Bigtreetech WiKi NEO

    [HDMI7 V1.0 Bigtreetech WiKi NEO](https://neo.bttwiki.com/zh/docs/accessories-docs/display/HDMI7-v1-display/)

<img src=/img/HDMI7/HDMI7_Title.webp width="600"/>

## **介绍**

<p>BIGTREETECH HDMI7 V1.0是由必趣创新科技（深圳）有限公司3D打印团队开发的通用7英寸HDMI显示屏。</p>

## **功能亮点**

- HDMI输入，可以与Raspberry Pi配合使用。
- 连接到电脑，它可以用作电脑显示器。
- 采用7英寸IPS电容触摸屏，分辨率1024x600，支持5点触控。
- 内置音频解码电路，支持3.5mm耳机插孔音频输出。
- 支持亮度和显示方向调整。

## **规格**

| 产品尺寸   | 100 x 165毫米                                     |
| ---------- | ------------------------------------------------- |
| 安装尺寸   | 100 x 165毫米。有关更多详细信息，请阅读：**尺寸** |
| 电源输入   | DC 5V                                             |
| 逻辑电压   | DC 3.3V                                           |
| 屏幕尺寸   | 7英寸IPS显示屏                                    |
| 屏幕分辨率 | 1024x600                                          |
| 屏幕视角   | 160°                                              |

## **尺寸**

<img src=/img/HDMI7/HDMI7_Dimension.webp width="600"/>

您可以在此处阅读更多详细信息：**BTT HDMI7_1.0_SIZE**

## **接口示意图**

<img src=/img/HDMI7/HDMI7_Interface.webp width="600"/>

## **硬件配置**

### **连接到显示输出设备**

<p>1.使用C型数据电缆将HDMI7连接到显示输出设备（与Raspberry Pi/PC/其他支持HDMI显示输出的设备兼容）。当连接到电脑时，电脑会在正常情况下自动加载驱动程序。在加载驱动程序之后，可以识别触摸设备。</p>

<p>2.使用HDMI电缆将HDMI7连接到显示输出设备。通常，连接HDMI电缆后，LCD可以在5秒内正常显示。</p>

### **音频输出**

将3.5毫米耳机/扬声器插入AUDIO接口，实现音频输出。

<img src=/img/HDMI7/HDMI7_Audio.webp width="600"/>

### **屏幕亮度调整**

<p>BIGTREETECH HDMI7 V1.0支持亮度调节，可以通过Ks1按钮增加亮度，通过Ks3按钮降低亮度。<br></p>

<img src=/img/HDMI7/HDMI7_Brightness.webp width="600"/>

### **显示方向调整**

BIGTREETECH HDMI7 V1.0支持通过Ks2按钮进行水平显示方向调整。

<img src=/img/HDMI7/HDMI7_Direction.webp width="600"/>

### **指示灯**

当主板通电时： 

电源指示灯D11（电源）红灯亮起，表示电源工作正常。

工作状态指示灯D12（状态）绿光闪烁，表示屏幕工作正常。

## **软件配置**

### **使用树莓派**

#### **HDMI显示输出**

1.在Raspberry Pi官方网站下载：

​	Raspberry Pi OS with desktop

​	Release date: April 4th 2022

​	System: 32-bit

​	Kernel version: 5.15

​	Debian version: 11 (bullseye)

 

2.将镜像写入TF卡，然后在config.txt中修改以下配置：

```
# uncomment to force a specific HDMI mode (this will force VGA)
hdmi_group=2
hdmi_mode=87
hdmi_cvt 1024 600 60 6 0 0 0
# uncomment to force a HDMI mode rather than DVI. This can make audio work in
# DMT (computer monitor) modes
hdmi_drive=1
```

#### **HDMI音频输出**

1.树莓派系统版本:	

​	Raspberry Pi OS with desktop

​	Release date: April 4th 2022

​	System: 32-bit

​	Kernel version: 5.15

​	Debian version: 11 (bullseye)

 

2.进入系统桌面后，右键单击右上角的音频源图标，然后选择HDMI。

<img src=/img/HDMI7/HDMI7_Desktop.webp width="600"/>

## 产品购买链接

**购买链接:**

https://biqu.equipment/products/bigtreetech-hdmi5-v1-0-hdmi7-v1-0?variant=39984058138722



**如果您对产品有任何问题，请与我们联系并提交支持工单**

https://biqu3d.com/pages/submit-a-ticket



**导航:**

BIQU官方网站：                            							  http://biqu3d.com

BIGTREETECH官方网站：            				 			 http://bigtree-tech.com

网上商店：                                          				 		https://biqu.equipment

BIGTREETECH官方群: 								  			  https://www.facebook.com/groups/bigtreetech

Discord: 																	   https://discord.gg/hhZsV7zk

Reddit:																		  https://www.reddit.com/r/BIGTREETECH/

微信公众号：																BIGTREETECH 

官方社群：

1群：																			190180312（已满）

2群：																			633401944

微信社群：																   关注微信公众号获取社群二维码

资料获取由微信公众号提供，关注公众号发送及消息即可获取（网盘链接）
