#!/bin/bash
# 在本机开一个只供自己访问的小服务器，再用浏览器打开汇报。从这里打开的汇报，里面的演示按钮能用上 AI 伴奏和话筒。
cd "$(dirname "$0")" || exit 1
PORT=8770
( sleep 1; open "http://127.0.0.1:$PORT/index.html" ) &
echo "ORBITA 汇报已启动。讲完以后关掉这个窗口即可。"
python3 -m http.server $PORT --bind 127.0.0.1
