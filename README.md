# Python 学习代码与 Jupyter Notebook

本项目保存 Python 知识点演示代码、练习代码和重新整理后的 Jupyter Notebook。原始 `.py` 文件保持原位置和原内容；`notebooks/` 中的章节依据代码实际知识点与前置依赖重新排序，因此原文件编号不等于 Notebook 章节编号。

## Notebook 学习目录

1. `01_Python基础变量与字符串.ipynb`
2. `02_列表的创建修改与组织.ipynb`
3. `03_for循环与数值列表.ipynb`
4. `04_列表切片复制与元组.ipynb`
5. `05_条件判断.ipynb`
6. `06_字典集合与嵌套.ipynb`
7. `07_用户输入与while循环.ipynb`
8. `08_函数.ipynb`
9. `09_模块与导入.ipynb`
10. `10_类对象与继承.ipynb`

建议按编号从上到下学习，并在每章内顺序运行代码单元格。

## 项目结构

```text
.
├─ 原始 Python 学习文件（保留不变）
├─ notebooks/
│  ├─ 01_...ipynb ～ 10_...ipynb
│  └─ support/
│     └─ math_tools.py
├─ scripts/
│  ├─ build_notebooks.py
│  └─ validate_notebooks.py
├─ docs/
│  ├─ source-code-inventory.md
│  ├─ notebook-organization-plan.md
│  └─ notebook-coverage-report.md
└─ requirements.txt
```

`notebooks/support/math_tools.py` 是本地模块教学副本，使第 09 章在克隆仓库后仍能稳定导入。它由构建脚本从根目录的原 `math_tools.py` 生成。

## Windows PowerShell 环境准备

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

如果 PowerShell 阻止激活脚本，也可以不激活，直接使用：

```powershell
.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## 启动 JupyterLab

```powershell
.venv\Scripts\Activate.ps1
jupyter lab
```

或不激活虚拟环境：

```powershell
.venv\Scripts\python.exe -m jupyterlab
```

## 交互式代码

第 07 章和第 08 章包含源代码中的 `input()` 知识点。为保证“全部运行”不会停在等待输入：

- 真实交互代码被封装为函数，默认只定义、不调用。
- 第 07 章使用模拟输入自动验证调查逻辑。
- 想练习键盘输入时，可按 Notebook 中“手工练习”的说明主动调用相应函数。

## 重新生成 Notebook

构建器使用显式知识映射，不根据文件名数字猜测章节：

```powershell
.venv\Scripts\python.exe scripts\build_notebooks.py
```

重复运行会稳定覆盖同名生成物、清空代码输出和执行序号；不会修改原始 `.py` 文件。若 `notebooks/` 中出现不在构建计划内的 Notebook，脚本会停止，避免误删用户文件。

## 验证 Notebook

```powershell
.venv\Scripts\python.exe scripts\validate_notebooks.py
```

验证内容包括 Notebook JSON/schema、一级标题、源文件元数据、空输出、空执行序号、逐单元格语法，以及内存副本的自顶向下执行。

## 分析文档

- `docs/source-code-inventory.md`：所有候选源文件的知识点、性质、依赖、错误与归属。
- `docs/notebook-organization-plan.md`：学习顺序、合并/拆分策略和源文件片段映射。
- `docs/notebook-coverage-report.md`：每个源文件到 Notebook 小节的覆盖关系。
