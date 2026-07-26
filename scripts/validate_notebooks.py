"""验证 notebooks/ 中的结构、代码语法和自顶向下可执行性。"""

from __future__ import annotations

import ast
from pathlib import Path

import nbformat
from nbclient import NotebookClient


ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK_DIR = ROOT / "notebooks"


def validate_structure(path: Path) -> nbformat.NotebookNode:
    """读取 Notebook，验证格式、标题、元数据和正式文件无输出。"""
    notebook = nbformat.read(path, as_version=4)
    nbformat.validate(notebook)

    if not notebook.cells:
        raise AssertionError(f"{path.name} 没有单元格")
    first_cell = notebook.cells[0]
    if first_cell.cell_type != "markdown" or not first_cell.source.startswith("# "):
        raise AssertionError(f"{path.name} 的首单元格不是一级标题")
    if "原始内容来源" not in first_cell.source:
        raise AssertionError(f"{path.name} 未在开头标明源文件")

    lesson_metadata = notebook.metadata.get("lesson", {})
    if not lesson_metadata.get("sources"):
        raise AssertionError(f"{path.name} 缺少 lesson.sources 元数据")

    for index, cell in enumerate(notebook.cells, start=1):
        if cell.cell_type == "code":
            if cell.execution_count is not None:
                raise AssertionError(f"{path.name} 第 {index} 个单元格有执行序号")
            if cell.outputs:
                raise AssertionError(f"{path.name} 第 {index} 个单元格残留输出")
    return notebook


def validate_python_syntax(path: Path, notebook: nbformat.NotebookNode) -> None:
    """逐代码单元格编译，便于精确定位缩进或语法问题。"""
    for index, cell in enumerate(notebook.cells, start=1):
        if cell.cell_type != "code" or not cell.source.strip():
            continue
        ast.parse(cell.source, filename=f"{path.name}:cell-{index}")


def execute_in_memory(path: Path, notebook: nbformat.NotebookNode) -> None:
    """在内存副本中执行，不把测试输出写回正式 Notebook。"""
    execution_copy = nbformat.from_dict(notebook)
    client = NotebookClient(
        execution_copy,
        timeout=120,
        kernel_name="python3",
        resources={"metadata": {"path": str(NOTEBOOK_DIR)}},
        allow_errors=False,
    )
    client.execute()


def main() -> None:
    notebook_paths = sorted(NOTEBOOK_DIR.glob("*.ipynb"))
    if not notebook_paths:
        raise FileNotFoundError("notebooks/ 中没有 Notebook")

    for path in notebook_paths:
        notebook = validate_structure(path)
        validate_python_syntax(path, notebook)
        execute_in_memory(path, notebook)
        print(f"通过：{path.name}")

    print(f"全部通过：{len(notebook_paths)} 个 Notebook。")


if __name__ == "__main__":
    main()
