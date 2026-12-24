# sld

个人练习仓库：Python 小脚本与零散笔记。

## 目录结构

```
.
├── python/                        # Python 脚本
│   ├── douban_top250.py           # 豆瓣电影 Top250 爬虫（requests + lxml，输出 CSV）
│   └── 数独2.py                    # 数独求解器（回溯法，输出全部解）
├── notes/                         # 笔记 / 说明文档
│   └── pycharm的一键激活.txt       # PyCharm 激活命令备忘
├── .gitignore
└── README.md
```

## 文件说明

### python/douban_top250.py

爬取豆瓣电影 Top250 的标题、评价人数与评分，共 10 页（`start=0..250`，步长 25），
结果写入脚本所在目录的 `doubao_top250.csv`（UTF-8）。

依赖：

```bash
pip install requests lxml
```

运行：

```bash
python python/douban_top250.py
```

> 说明：脚本内的请求头含硬编码 Cookie 与 User-Agent，运行前请替换为你自己的值；
> 请求频率过高可能触发豆瓣反爬。

### python/数独2.py

回溯法数独求解器。输入为 9×9 二维列表（`0` 表示空格），在 `if __name__ == "__main__"` 中修改盘面后运行：

```bash
python python/数独2.py
```

输出所有解（默认最多 20 个，`max_solutions` 可调），无解时提示「该数独无解」。

### notes/pycharm的一键激活.txt

PyCharm 激活命令备忘，仅作个人记录。

## 备注

- 仓库为个人练习用途，代码未经生产环境验证。
- `.workbuddy/` 为本地工作区日志目录，已在 `.gitignore` 中排除。
