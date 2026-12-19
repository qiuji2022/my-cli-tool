# my-cli-tool

一个基于 Python 的通用命令行工具（CLI），内置最小可运行入口，可直接本地安装运行。

## 环境要求

- Python >= 3.9

## 目录结构

```
my-cli-tool/
├── src/
│   └── my_cli_tool/
│       ├── __init__.py   # 版本号
│       ├── __main__.py   # 支持 python -m my_cli_tool
│       └── cli.py        # CLI 入口与参数解析
├── pyproject.toml       # 项目元数据、依赖与命令入口
├── .gitignore
├── LICENSE              # MIT License
└── README.md
```

## 本地安装

```bash
# 克隆仓库
git clone https://github.com/qiuji2022/my-cli-tool.git
cd my-cli-tool

# 建议创建虚拟环境
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

# 以可编辑模式安装
pip install -e .
```

## 使用

```bash
# 直接运行（安装后可用）
my-cli-tool
my-cli-tool 世界

# 模块方式运行，无需安装
python -m my_cli_tool

# 查看版本
my-cli-tool --version
```

默认行为：无参数时输出 `Hello from my-cli-tool!`；传入名称参数时输出问候语。

## 开发

1. 完成「本地安装」后，在 `src/my_cli_tool/cli.py` 中扩展子命令与参数。
2. 需要新增第三方依赖时，写入 `pyproject.toml` 的 `[project].dependencies`。
3. 本地运行验证后提交。

## License

[MIT](./LICENSE)
