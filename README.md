# BaiduPanCheck

百度网盘会员成长任务自动执行脚本：签到、每日答题、查询当前会员等级与成长值。

## 功能

- 会员签到
- 每日答题
- 查询会员等级与成长值
- 支持从 cookies.txt 读取 Cookie

## 使用方式

1. 准备 Cookie
   - 打开网页版百度网盘，登录后从浏览器获取完整 Cookie 字符串。
   - 将 Cookie 内容粘贴到同目录的 cookies.txt 文件中（一行即可）。

2. 运行脚本
   - 双击运行 run-checkin.bat。

## 目录说明

- BaiduPan-Checkin.py  主脚本
- run-checkin.bat       Windows 双击运行入口
- cookies.txt           Cookie 存放文件

## 定时执行（可选）

可以使用 Windows 任务计划程序每天定时执行 run-checkin.bat。

## 说明

- Cookie 过期后需要更新 cookies.txt。
- 如需改用环境变量，也可设置 BAIDU_COOKIE。
