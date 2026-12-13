```
# mydoglang 🐶
狗狗中文编程语言，一个简易中文脚本解释器。

> pip安装包名字：**mydoglang**
> Python导入模块名字：**mydoglang**

## 依赖
安装mydoglang会自动安装依赖库：
- mydoglib
- mycatlib

## 安装
```bash
pip install mydoglang
pip install mydoglib
pip install mycatlib
```

## 快速使用

```
from mydoglang import DogInterpreter

interp = DogInterpreter()

code = """
变量 a = 10
变量 b = 30
如果 a < b 那么
    打印 "a小于b"
否则
    打印 "a大于等于b"
结束如果
打印 a
打印 b
"""

interp.run(code)
```

## 支持关键字

- `变量`：定义变量
- `打印`：输出内容
- `如果`：条件判断开头
- `那么`：可选，跟在条件后面
- `否则`：条件不成立就跑这块
- `结束如果`：条件判断关门收工

## 支持运算比较

支持 `>` `<` `==`

字符串必须套双引号 `"文本内容"`，单引号不认哦！

## 示例代码

```
from mydoglang import DogInterpreter

d = DogInterpreter()

demo = """
变量 狗狗 = 66
打印 "狗狗语言启动成功！"
打印 狗狗
如果 狗狗 == 66 那么
    打印 "数值匹配！"
否则
    打印 "数值不对，哪里出问题啦"
结束如果
"""

d.run(demo)
```

## 注意（重要警告⚠️）

- 目前只支持单层 if，嵌套如果还没学会，写了直接罢工
- 字符串只认双引号 `"内容"`
- 两种写法都能用：`如果 条件` 或者 `如果 条件 那么`
- 这个库要带上两个小伙伴 mydoglib、mycatlib，别丢下它们！
- 不要乱混 1.0.X 的老写法！乱搭代码解释器会摆烂，后果自负😆