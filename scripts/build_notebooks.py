"""根据当前项目中的原始 Python 学习代码生成结构化 Jupyter Notebook。

本脚本只读取根目录下的原始 .py 文件，并写入 notebooks/。
原始 .py 文件不会被删除、覆盖或移动。
"""

from __future__ import annotations

from pathlib import Path
from textwrap import dedent

import nbformat


ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK_DIR = ROOT / "notebooks"
SUPPORT_DIR = NOTEBOOK_DIR / "support"


def markdown(text: str) -> nbformat.NotebookNode:
    """创建排版稳定的 Markdown 单元格。"""
    return nbformat.v4.new_markdown_cell(dedent(text).strip())


def code(text: str, *, tags: list[str] | None = None) -> nbformat.NotebookNode:
    """创建无输出、无执行序号的代码单元格。"""
    cell = nbformat.v4.new_code_cell(dedent(text).strip())
    cell["execution_count"] = None
    cell["outputs"] = []
    if tags:
        cell["metadata"]["tags"] = tags
    return cell


def read_source(relative_path: str) -> str:
    """读取并验证一个 UTF-8 原始源文件。"""
    path = ROOT / relative_path
    if not path.is_file():
        raise FileNotFoundError(f"找不到源文件：{path}")
    return path.read_text(encoding="utf-8")


def source_intro(title: str, sources: list[str], scope_note: str = "") -> nbformat.NotebookNode:
    """生成每章统一的来源和学习目标说明。"""
    source_lines = "\n".join(f"- `{item}`" for item in sources)
    scope = f"\n\n> {scope_note}" if scope_note else ""
    return markdown(
        f"""
        # {title}

        ## 本章内容

        本章按知识依赖重新组织原始代码，目标是边阅读、边运行、边验证。代码单元格默认互相独立；
        需要复用前文定义时，会在文字中明确说明。

        **原始内容来源：**

        {source_lines}{scope}
        """
    )


def chapter_01() -> list[nbformat.NotebookNode]:
    sources = ["hello.py（第 1 行）", "july7.py（全部）", "fullname.py（全部）", "数.py（第 1～4 行）"]
    return [
        source_intro("01 Python 基础、变量与字符串", sources, "仅使用 `数.py` 的赋值和数值部分；其第 5 行模块导入放在第 09 章。"),
        markdown(
            """
            ## 学习目标

            - 理解 Python 程序从上到下执行的基本方式。
            - 会使用 `print()` 输出文本和变量。
            - 会创建变量，并认识字符串、整数、常量命名和多变量赋值。
            - 会使用字符串方法、f-string、换行、制表符和空白清理方法。
            """
        ),
        markdown(
            """
            ## 1. 第一条 Python 输出

            `print()` 会把括号中的内容输出到屏幕。字符串需要放在引号中。
            """
        ),
        code(
            """
            print("Hello, world!")
            """
        ),
        markdown(
            """
            ## 2. 变量、整数与基本运算

            变量名指向一个值。`x, y, z = 0, 0, 0` 是多变量赋值；全大写名称通常用来表示约定不变的常量。
            """
        ),
        code(
            """
            x, y, z = 0, 0, 0
            print(x + y + z)

            MAX_VALUE = 5000
            print(x + y + z + MAX_VALUE)
            """
        ),
        markdown(
            """
            ## 3. 字符串方法

            `title()` 将每个单词的首字母大写，`lower()` 转为小写，`upper()` 转为大写。
            这些方法返回新字符串，不会直接修改原变量。
            """
        ),
        code(
            """
            name = "ada lovelace"
            print(name.title())
            print(name.lower())
            print(name.upper())
            print("原变量仍然是：", name)
            """
        ),
        markdown(
            """
            ## 4. f-string

            在字符串前加 `f`，就能用 `{变量或表达式}` 把值嵌入文本。
            """
        ),
        code(
            """
            first_name = "ada"
            last_name = "lovelace"
            full_name = f"{first_name} {last_name}"
            message = f"Hello, {full_name.title()}!"
            print(message)
            """
        ),
        markdown(
            """
            ## 5. 换行、制表符与清理空白

            `\\n` 表示换行，`\\t` 表示制表符。`lstrip()`、`rstrip()` 和 `strip()` 分别清理左侧、右侧和两侧空白。
            """
        ),
        code(
            r"""
            languages = "Languages:\n\tPython\n\tC\n\tC++\n\tJava"
            print(languages)

            raw_name = "\t george washington \n"
            print("原始表示：", repr(raw_name))
            print("清理后：", raw_name.strip())
            """
        ),
        markdown(
            """
            ### 源代码中的字符串转义问题

            `fullname.py` 使用了反斜杠加弯引号。反斜杠不是弯引号的有效转义符，可能触发警告并留下多余字符。
            修正版直接用单引号包住含双引号的文本。
            """
        ),
        code(
            """
            quote = 'Albert Einstein once said, "A person who never made a mistake never tried anything new."'
            print(quote)
            """
        ),
        markdown(
            """
            ## 练习

            创建姓名变量，分别输出标准问候、全大写姓名和带缩进的学习计划。
            """
        ),
        code(
            """
            learner_name = "eric"
            print(f"Hello, {learner_name.title()}, would you like to learn Python today?")
            print(learner_name.upper())
            print("\tToday: variables and strings")
            """
        ),
        markdown(
            """
            ## 本章小结

            Python 程序按顺序执行；变量保存数据；字符串方法和 f-string 能完成常见文本处理。
            遇到 `\\n`、`\\t` 和引号时，要区分真正的转义序列与普通字符。
            """
        ),
    ]


def chapter_02() -> list[nbformat.NotebookNode]:
    sources = ["3.1.py（全部）", "3.2.py（全部）", "3.3.py（全部）", "3.3prac.py（全部）", "3.3习题.py（全部）"]
    return [
        source_intro("02 列表的创建、修改与组织", sources),
        markdown(
            """
            ## 学习目标

            - 会创建列表并使用正、负索引访问元素。
            - 会修改、添加和删除列表元素。
            - 理解 `del`、`pop()` 和 `remove()` 的区别。
            - 会使用 `sort()`、`sorted()`、`reverse()` 和 `len()`。
            """
        ),
        markdown(
            """
            ## 1. 创建和访问列表

            列表用方括号表示，索引从 `0` 开始。索引 `-1` 表示最后一个元素。
            """
        ),
        code(
            """
            fruits = ["apple", "banana", "orange"]
            print(fruits)
            print("第一个：", fruits[0])
            print("最后一个：", fruits[-1])
            print(f"I love {fruits[2].title()}.")
            """
        ),
        markdown(
            """
            ## 2. 修改与添加元素

            对索引重新赋值可以修改元素；`append()` 在末尾添加；`insert()` 在指定索引前插入。
            """
        ),
        code(
            """
            fruits = ["apple", "banana", "orange"]
            fruits[0] = "melon"
            fruits.append("grape")
            fruits.insert(1, "pear")
            print(fruits)

            subjects = []
            subjects.append("math")
            subjects.append("history")
            subjects.append("chemistry")
            print(subjects)
            """
        ),
        markdown(
            """
            ## 3. 删除元素

            - `del list[index]`：知道索引，不需要继续使用被删值。
            - `pop()`：删除并返回末尾元素。
            - `pop(index)`：删除并返回指定索引元素。
            - `remove(value)`：按值删除第一次出现的元素。

            原 `3.2.py` 在 `pop(1)` 前写成“删除最后的元素”，这里修正为“删除指定索引的元素”。
            """
        ),
        code(
            """
            subjects = ["geography", "math", "history", "chemistry"]
            del subjects[0]
            last_subject = subjects.pop()
            favorite_subject = subjects.pop(1)
            print("剩余：", subjects)
            print("末尾弹出：", last_subject)
            print("指定位置弹出：", favorite_subject)

            fruits = ["melon", "banana", "orange", "grape"]
            fruits.remove("grape")
            print(fruits)
            """
        ),
        markdown(
            """
            ## 4. 排序、反转和长度

            `sort()` 原地永久排序，`sorted()` 返回临时排序结果，`reverse()` 反转当前顺序，`len()` 返回元素个数。
            字符串默认按字符的 Unicode 码位逐项比较，并不是简单比较字符串长度。
            """
        ),
        code(
            """
            cars = ["byd", "honda", "nissan", "benz"]
            print("临时排序：", sorted(cars))
            print("原列表：", cars)

            cars.sort()
            print("永久排序：", cars)
            cars.reverse()
            print("反转：", cars)
            print("长度：", len(cars))
            """
        ),
        markdown(
            """
            ## 练习 1：旅行地点（参考实现）

            本练习来自 `3.3prac.py`，用于比较临时排序和原地排序。
            """
        ),
        code(
            """
            places = ["washington", "paris", "guilin", "soochow", "san jose"]
            print("临时排序：", sorted(places))
            print("原顺序：", places)
            places.reverse()
            print("反转后：", places)
            places.sort()
            print("永久排序后：", places)
            """
        ),
        markdown(
            """
            ## 练习 2：邀请名单（参考实现）

            删除列表元素时索引会变化。连续删除时要特别注意顺序；反复使用 `pop()` 更适合从末尾逐个移除。
            """
        ),
        code(
            """
            members = ["anna", "john", "ben"]
            print(f"{members[2]} 不能来")
            members[2] = "kris"
            members.insert(0, "ann")
            members.insert(1, "hans")
            members.append("huss")

            while len(members) > 2:
                removed_member = members.pop()
                print(f"很抱歉你不能来，{removed_member}")

            for member in members:
                print(f"你仍然可以参加，{member}")

            del members[1]
            del members[0]
            print("最终名单：", members)
            """
        ),
        markdown(
            """
            ## 本章小结

            列表是可变、有顺序的数据结构。选择删除方法时，关键在于是否知道索引、是否知道值，以及是否还要使用被删除的元素。
            """
        ),
    ]


def chapter_03() -> list[nbformat.NotebookNode]:
    sources = ["4.1遍历.py（全部）", "4.1prac.py（全部）", "4.3数值列表.py（全部）", "4.3prac.py（全部，百万次输出改为有界预览）"]
    return [
        source_intro("03 for 循环与数值列表", sources),
        markdown(
            """
            ## 学习目标

            - 理解 `for` 循环和缩进。
            - 会使用 `range()` 生成整数序列。
            - 会创建数值列表，并使用 `min()`、`max()`、`sum()`。
            - 会用普通循环和列表推导式生成列表。
            """
        ),
        markdown(
            """
            ## 1. 遍历列表

            遍历就是按顺序逐个访问数据结构中的元素。缩进代码属于循环体；取消缩进表示循环结束。
            """
        ),
        code(
            """
            fruits = ["mango", "apple", "banana"]
            for fruit in fruits:
                print(f"{fruit.title()}, I really love it.")
                print(f"So I need some {fruit.title()}.")

            print("Goodbye.")
            """
        ),
        markdown(
            """
            ## 2. 遍历练习（参考实现）

            下面合并 `4.1prac.py` 中的披萨和动物练习。
            """
        ),
        code(
            """
            pizzas = ["mozzarella", "americano", "hawaii"]
            for pizza in pizzas:
                print(f"I like {pizza.title()} pizza.")
            print("I really love pizza.")

            animals = ["cow", "pig", "dog"]
            for animal in animals:
                print(f"A {animal} can be helpful to people.")
            """
        ),
        markdown(
            """
            ## 3. `range()` 与数值列表

            `range(start, stop, step)` 左闭右开，因此 `stop` 不会被包含。省略 `start` 时默认从 `0` 开始。
            """
        ),
        code(
            """
            for value in range(1, 5):
                print(value)

            numbers = list(range(1, 6))
            even_numbers = list(range(2, 11, 2))
            print(numbers)
            print(even_numbers)
            """
        ),
        markdown(
            """
            ## 4. 生成平方数并做统计

            `**` 是幂运算符。先用循环构建列表，再计算最小值、最大值与总和。
            """
        ),
        code(
            """
            squares = []
            for value in range(1, 11):
                squares.append(value ** 2)

            print(squares)
            print("最小值：", min(squares))
            print("最大值：", max(squares))
            print("总和：", sum(squares))
            """
        ),
        markdown(
            """
            ## 5. 列表推导式

            列表推导式把“表达式 + 循环”压缩为一行，适合逻辑简单的列表生成任务。
            """
        ),
        code(
            """
            squares = [value ** 2 for value in range(1, 11)]
            cubes = [value ** 3 for value in range(1, 11)]
            print("平方：", squares)
            print("立方：", cubes)
            """
        ),
        markdown(
            """
            ## 练习：大规模数值列表（参考实现）

            原 `4.3prac.py` 会逐行打印一百万个整数，既慢又产生无意义的大输出。
            修正版仍创建相同范围并完成统计，但只预览前后各 5 项。
            """
        ),
        code(
            """
            million_numbers = list(range(1, 1_000_001))
            print("前 5 项：", million_numbers[:5])
            print("后 5 项：", million_numbers[-5:])
            print("最小值：", min(million_numbers))
            print("最大值：", max(million_numbers))
            print("总和：", sum(million_numbers))
            """
        ),
        markdown(
            """
            ## 练习：奇数、3 的倍数和立方数（参考实现）
            """
        ),
        code(
            """
            odd_numbers = list(range(1, 21, 2))
            multiples_of_three = list(range(3, 31, 3))
            cubes = [value ** 3 for value in range(1, 11)]
            print("奇数：", odd_numbers)
            print("3 的倍数：", multiples_of_three)
            print("立方数：", cubes)
            """
        ),
        markdown(
            """
            ## 本章小结

            `for` 循环适合逐项处理；`range()` 适合生成规律整数；列表推导式适合简洁的映射式生成。
            面对大量数据时，应优先输出摘要而不是全部内容。
            """
        ),
    ]


def chapter_04() -> list[nbformat.NotebookNode]:
    sources = ["4.4使用列表的一部分.py（全部）", "4.4prac.py（全部）", "4.5.py（全部）", "4.5prac.py（全部）"]
    return [
        source_intro("04 列表切片、复制与元组", sources),
        markdown(
            """
            ## 学习目标

            - 会使用切片提取列表的一部分。
            - 会遍历切片并使用 `[:]` 复制列表。
            - 理解列表副本与原列表互不影响。
            - 理解元组不可变，但元组变量可以重新赋值。
            """
        ),
        markdown(
            """
            ## 1. 列表切片

            切片格式是 `列表[开始:结束:步长]`，仍然遵循左闭右开规则。开始或结束索引可以省略。
            """
        ),
        code(
            """
            numbers = [value ** 2 for value in range(1, 11)]
            print(numbers[0:3])
            print(numbers[:4])
            print(numbers[-3:])
            print(numbers[::2])
            """
        ),
        markdown(
            """
            ## 2. 遍历切片并复制列表

            `original[:]` 创建浅复制。对于当前的字符串元素，修改一个列表不会影响另一个列表。
            """
        ),
        code(
            """
            numbers = [value ** 2 for value in range(1, 11)]
            for number in numbers[:4]:
                print(number)

            copied_numbers = numbers[:]
            copied_numbers.append(121)
            print("原列表：", numbers)
            print("副本：", copied_numbers)
            """
        ),
        markdown(
            """
            ## 3. 切片练习（参考实现）
            """
        ),
        code(
            """
            numbers = [value ** 2 for value in range(1, 10)]
            print("前三项：", numbers[:3])
            print("中间三项：", numbers[3:6])
            print("最后三项：", numbers[-3:])

            favorite_pizzas = ["mozzarella", "americano", "hawaii"]
            friend_pizzas = favorite_pizzas[:]
            favorite_pizzas.append("naples")
            friend_pizzas.append("pepperoni")
            print("我的披萨：", favorite_pizzas)
            print("朋友的披萨：", friend_pizzas)
            """
        ),
        markdown(
            """
            ## 4. 元组

            元组用圆括号表示，元素不可修改。只有一个元素的元组必须保留尾随逗号，例如 `(3,)`。
            """
        ),
        code(
            """
            dimensions = (20, 10)
            for dimension in dimensions:
                print(dimension)

            single_value = (3,)
            print(single_value, type(single_value))
            """
        ),
        markdown(
            """
            ### 错误示例：修改元组元素

            直接修改元组会触发 `TypeError`。用 `try-except` 捕获后，错误示例不会中断 Notebook。
            """
        ),
        code(
            """
            dimensions = (20, 10)
            try:
                dimensions[0] = 30
            except TypeError as error:
                print("元组元素不能修改：", error)
            """
        ),
        markdown(
            """
            ## 5. 重新定义元组变量

            元组自身不可变，但变量可以改为指向一个新元组。
            原 `4.5prac.py` 在输出前连续赋值两次，导致旧菜单不可见；修正版分别输出旧菜单和新菜单。
            """
        ),
        code(
            """
            restaurant_menu = ("pie", "rice", "noodles", "burger", "potato")
            print("原菜单：")
            for food in restaurant_menu:
                print(food)

            restaurant_menu = ("pie", "rice", "banana", "burger", "apple")
            print("新菜单：")
            for food in restaurant_menu:
                print(food)
            """
        ),
        markdown(
            """
            ## 本章小结

            切片返回新列表，可用于提取和复制；元组用于表达不应原地修改的一组值。
            “对象不可变”和“变量不能重新赋值”是两个不同概念。
            """
        ),
    ]


def chapter_05() -> list[nbformat.NotebookNode]:
    sources = ["5.1.py（全部，修正变量误用和误导性输出）"]
    return [
        source_intro("05 条件判断", sources),
        markdown(
            """
            ## 学习目标

            - 会进行相等、不等和大小比较。
            - 会使用 `and`、`or`、`in` 和 `not in`。
            - 会编写 `if`、`if-else` 和 `if-elif-else`。
            - 会将条件判断与列表遍历、空列表检查结合。
            """
        ),
        markdown(
            """
            ## 1. 布尔表达式与 `if-else`

            `=` 是赋值，`==` 才是相等比较。条件表达式的结果是 `True` 或 `False`。
            """
        ),
        code(
            """
            cars = ["audi", "byd", "honda", "toyota"]
            for car in cars:
                if car == "byd":
                    print(car.upper())
                else:
                    print(car.title())

            fruit = "apple"
            if fruit != "banana":
                print("fruit 不是 banana")
            """
        ),
        markdown(
            """
            ## 2. 数值比较与逻辑运算

            `and` 要求两边都成立，`or` 只要求至少一边成立。
            """
        ),
        code(
            """
            score = 85
            print(score == 85)
            print(score != 60)
            print(score > 90)
            print(score >= 80)

            age_a = 10
            age_b = 20
            print((age_a == 10) and (age_b == 20))
            print((age_a == 20) or (age_b == 20))
            """
        ),
        markdown(
            """
            ## 3. 成员检查

            `in` 检查元素是否存在，`not in` 检查元素是否不存在。
            """
        ),
        code(
            """
            square_numbers = [value ** 2 for value in range(1, 10)]
            print("1 是否存在：", 1 in square_numbers)
            print("4 是否不存在：", 4 not in square_numbers)
            print("81 是否存在：", 81 in square_numbers)
            """
        ),
        markdown(
            """
            ## 4. 多分支判断

            `if-elif-else` 从上到下检查，命中一个分支后就停止。
            原文件最后一个条件误用了 `age`，应统一使用 `visitor_age`，否则逻辑依赖前文同名变量。
            """
        ),
        code(
            """
            visitor_age = 12
            if visitor_age < 4:
                price = 0
            elif visitor_age < 18:
                price = 25
            elif visitor_age < 65:
                price = 40
            else:
                price = 20

            print(f"Your admission cost is ${price}.")
            """
        ),
        markdown(
            """
            ## 5. 多个独立条件

            如果多个条件都需要分别执行，就使用多个独立的 `if`。一个 `if` 本身也可以通过 `and`、`or` 组合多个条件。
            """
        ),
        code(
            """
            available_numbers = [value ** 2 for value in range(1, 10)]
            if 9 in available_numbers:
                print("9 is here")
            if 1 in available_numbers:
                print("1 is here")
            """
        ),
        markdown(
            """
            ## 6. 条件判断与列表

            空列表在条件判断中为 `False`。检查某个值是否存在时，直接使用 `in` 通常比在循环中反复输出“未找到”更清楚。
            """
        ),
        code(
            """
            values = []
            if values:
                for value in values:
                    print(value)
            else:
                print("列表为空")

            multiples_of_three = [value * 3 for value in range(1, 10)]
            square_numbers = [value ** 2 for value in range(1, 10)]
            common_values = []
            for value in multiples_of_three:
                if value in square_numbers:
                    common_values.append(value)
            print("共同元素：", common_values)
            """
        ),
        markdown(
            """
            ## 练习

            根据成绩输出等级，并额外判断是否达到优秀线。
            """
        ),
        code(
            """
            score = 92
            if score >= 90:
                grade = "A"
            elif score >= 80:
                grade = "B"
            elif score >= 60:
                grade = "C"
            else:
                grade = "D"

            print("等级：", grade)
            if score >= 90:
                print("达到优秀线")
            """
        ),
        markdown(
            """
            ## 本章小结

            条件判断负责控制程序分支。要特别留意 `=` 与 `==`、变量名一致性、分支顺序，以及输出文字是否真的对应条件结果。
            """
        ),
    ]


def chapter_06() -> list[nbformat.NotebookNode]:
    sources = ["6.1.py（全部，补全嵌套字典示例输出并修正键名拼写）"]
    return [
        source_intro("06 字典、集合与嵌套", sources),
        markdown(
            """
            ## 学习目标

            - 会创建、访问、添加、修改和删除字典键值对。
            - 会使用 `get()` 安全读取可能不存在的键。
            - 会遍历键、值和键值对。
            - 理解集合去重及列表、字典之间的嵌套。
            """
        ),
        markdown(
            """
            ## 1. 创建和访问字典

            字典使用花括号，以“键: 值”保存数据。通过键而不是位置索引读取值。
            """
        ),
        code(
            """
            apple = {"color": "red", "price": 1}
            print(apple["color"])
            print(f"苹果的价格为 {apple['price']}")

            apple["weight"] = 3
            print(apple)
            """
        ),
        markdown(
            """
            ## 2. 从空字典开始及删除键值对

            原文件把 `weight` 写成 `wieght`，修正版统一键名，避免后续访问出现 `KeyError`。
            """
        ),
        code(
            """
            banana = {}
            banana["color"] = "yellow"
            banana["price"] = 2
            banana["weight"] = 3
            banana["length"] = 4
            del banana["length"]
            print(banana)
            """
        ),
        markdown(
            """
            ## 3. `get()` 安全读取

            `dictionary.get(key, default)` 在键不存在时返回默认值，不会抛出 `KeyError`。
            """
        ),
        code(
            """
            favorite_fruits = {
                "anna": "apple",
                "ben": "banana",
                "hans": "melon",
            }
            print(favorite_fruits["anna"])
            print(favorite_fruits.get("jason", "no value here"))
            """
        ),
        markdown(
            """
            ## 4. 遍历字典

            `items()` 同时取得键和值，`keys()` 取得键，`values()` 取得值。直接遍历字典也会得到键。
            """
        ),
        code(
            """
            favorite_fruits = {
                "anna": "apple",
                "ben": "banana",
                "hans": "melon",
            }

            for person, fruit in favorite_fruits.items():
                print(f"{person}: {fruit}")

            print("排序后的键：")
            for person in sorted(favorite_fruits):
                print(person)
            """
        ),
        markdown(
            """
            ## 5. 集合去重

            `set()` 创建不含重复元素的集合。集合不保证按原列表顺序显示。
            """
        ),
        code(
            """
            favorite_fruits = {
                "anna": "apple",
                "ben": "banana",
                "hans": "melon",
                "eric": "apple",
            }
            unique_fruits = set(favorite_fruits.values())
            print(unique_fruits)
            """
        ),
        markdown(
            """
            ## 6. 列表中嵌套字典
            """
        ),
        code(
            """
            fruits = []
            for _ in range(10):
                fruits.append({"size": 1, "price": 2})

            fruits[1]["size"] = 10
            for fruit in fruits[3:5]:
                if fruit["size"] == 1:
                    fruit["size"] = 114

            print("前五项：", fruits[:5])
            """
        ),
        markdown(
            """
            ## 7. 字典中嵌套列表和字典

            嵌套结构适合表达“一个对象包含多项信息”的数据。
            原 `6.1.py` 最后的循环只计算了姓名和地点但没有输出，这里补全显示。
            """
        ),
        code(
            """
            pizza = {
                "crust": "thick",
                "toppings": ["mushrooms", "extra cheese"],
            }
            print(pizza)

            users = {
                "aeinstein": {
                    "first": "albert",
                    "last": "einstein",
                    "location": "princeton",
                },
                "mcurie": {
                    "first": "marie",
                    "last": "curie",
                    "location": "paris",
                },
            }

            for username, user_info in users.items():
                full_name = f"{user_info['first']} {user_info['last']}"
                location = user_info["location"]
                print(f"{username}: {full_name.title()} - {location.title()}")
            """
        ),
        markdown(
            """
            ## 练习

            建立一个学生字典，其中课程列表是字典中的一个值，然后逐项输出。
            """
        ),
        code(
            """
            student = {
                "name": "Ada",
                "courses": ["Python", "Data Structures"],
            }
            print("学生：", student["name"])
            for course in student["courses"]:
                print("课程：", course)
            """
        ),
        markdown(
            """
            ## 本章小结

            字典用键组织信息，集合适合去重，嵌套结构能够表示更复杂的数据。
            访问嵌套数据时，应逐层确认当前对象是列表还是字典。
            """
        ),
    ]


def chapter_07() -> list[nbformat.NotebookNode]:
    sources = ["7.1.py（全部）"]
    return [
        source_intro("07 用户输入与 while 循环", sources, "交互函数会保留，但默认不直接等待键盘输入；自动验证使用可控的模拟输入。"),
        markdown(
            """
            ## 学习目标

            - 会使用 `input()` 获取文本，并用 `int()` 转换整数。
            - 理解 `for` 与 `while` 的适用场景。
            - 会使用条件、标志、`break` 和 `continue` 控制循环。
            - 会用 `while` 处理列表并收集字典数据。
            """
        ),
        markdown(
            """
            ## 1. `input()` 和类型转换

            `input()` 的返回值总是字符串。下面只定义交互函数，不在自动执行时调用。
            需要手工体验时，运行定义单元格后调用 `greet_from_input()` 或 `read_age_from_input()`。
            """
        ),
        code(
            """
            def greet_from_input():
                name = input("Enter your name: ")
                print(f"Hello, {name}!")


            def read_age_from_input():
                age = int(input("Enter your age: "))
                print(f"You are {age} years old.")
            """
        ),
        markdown(
            """
            ## 2. 取余与奇偶判断

            `%` 返回余数。整数除以 2 的余数为 0 时，它是偶数。
            """
        ),
        code(
            """
            def classify_parity(number):
                if number % 2 == 0:
                    return "偶数"
                return "奇数"


            for number in [7, 12]:
                print(number, classify_parity(number))
            """
        ),
        markdown(
            """
            ## 3. 基础 `while` 循环

            `while` 在条件为真时持续执行。循环体必须改变相关状态，否则可能形成死循环。
            """
        ),
        code(
            """
            current = 1
            while current <= 5:
                print(current)
                current += 1
            """
        ),
        markdown(
            """
            ## 4. 条件、标志与 `break`

            以下函数保留三种交互控制方式。提示字符串补上换行和空格，避免原文件中两段文字直接粘连。
            定义函数不会触发输入。
            """
        ),
        code(
            """
            def echo_until_quit():
                prompt = "\\nEnter something and I will repeat it. "
                prompt += "Enter 'quit' to end: "
                message = ""
                while message != "quit":
                    message = input(prompt)
                    if message != "quit":
                        print(message)


            def echo_with_flag():
                prompt = "\\nEnter something; enter 'quit' to end: "
                active = True
                while active:
                    message = input(prompt)
                    if message == "quit":
                        active = False
                    else:
                        print(message)


            def echo_with_break():
                while True:
                    message = input("Enter something; enter 'quit' to end: ")
                    if message == "quit":
                        break
                    print(message)
            """
        ),
        markdown(
            """
            ## 5. `continue`

            `continue` 跳过当前这一次循环，继续下一次；`break` 则直接结束整个循环。
            """
        ),
        code(
            """
            for value in range(5):
                if value == 2:
                    continue
                print(value)
            """
        ),
        markdown(
            """
            ## 6. 用 `while` 处理列表
            """
        ),
        code(
            """
            numbers = [10, 20, 30, 40, 50]
            index = 0
            while index < len(numbers):
                print(numbers[index])
                index += 1

            unprocessed_numbers = [1, 2, 3, 4, 5]
            processed_numbers = []
            while unprocessed_numbers:
                current_number = unprocessed_numbers.pop()
                processed_numbers.append(current_number)

            print("处理结果：", processed_numbers)
            """
        ),
        markdown(
            """
            ## 7. 交互式调查与自动验证

            将输入函数作为参数传入，默认仍使用真正的 `input()`；测试时传入模拟函数，就能自动执行而不等待人工输入。
            """
        ),
        code(
            """
            def run_language_survey(input_function=input):
                responses = {}
                while True:
                    name = input_function("请输入你的名字：")
                    answer = input_function("请输入你喜欢的编程语言：")
                    responses[name] = answer
                    repeat = input_function("是否继续？输入 yes 或 no：")
                    if repeat == "no":
                        break
                return responses


            simulated_answers = iter(["Ada", "Python", "yes", "Ben", "C++", "no"])
            simulated_input = lambda _prompt: next(simulated_answers)
            survey_results = run_language_survey(simulated_input)
            for name, answer in survey_results.items():
                print(f"{name} 喜欢 {answer}")
            """
        ),
        markdown(
            """
            ## 手工练习

            若要体验真实键盘输入，可在新单元格中运行：

            ```python
            greet_from_input()
            # 或
            echo_with_break()
            ```

            自动“全部运行”不会调用这些函数，因此不会卡在等待输入。
            """
        ),
        markdown(
            """
            ## 本章小结

            `input()` 适合获取交互数据；`while` 适合次数未知、由状态决定何时结束的任务。
            写循环时必须明确退出条件，并区分 `break` 与 `continue`。
            """
        ),
    ]


def chapter_08() -> list[nbformat.NotebookNode]:
    sources = ["8.1函数.py（第 1～135 行）"]
    return [
        source_intro("08 函数", sources, "模块导入部分（第 136～157 行）单独放在第 09 章。"),
        markdown(
            """
            ## 学习目标

            - 会定义并调用函数。
            - 理解形参、实参、位置实参、关键字实参和默认值。
            - 会返回字符串和字典。
            - 理解列表参数的修改、副本传递、`*args` 和 `**kwargs`。
            """
        ),
        markdown(
            """
            ## 1. 定义和调用函数

            `def` 定义函数。函数体缩进，调用函数时才会执行函数体。
            """
        ),
        code(
            """
            def greet():
                print("Hello!")


            def greet_user(username):
                print(f"Hello, {username.title()}!")


            greet()
            greet_user("ben")
            """
        ),
        markdown(
            """
            ## 2. 位置实参、关键字实参与默认值
            """
        ),
        code(
            """
            def describe_user(name, age):
                print(f"{name}, you are {age} years old.")


            describe_user("Jason", 12)
            describe_user(age=12, name="Jason")


            def format_name(first_name, last_name, middle_name=""):
                if middle_name:
                    full_name = f"{first_name} {middle_name} {last_name}"
                else:
                    full_name = f"{first_name} {last_name}"
                return full_name.title()


            print(format_name("benjamin", "franklin"))
            print(format_name("massen", "ludwig", "mortz"))
            """
        ),
        markdown(
            """
            ## 3. 返回值与字典

            避免把函数命名为 `dict`，因为这会遮蔽 Python 内置的 `dict` 类型。
            """
        ),
        code(
            """
            def build_person(first_name, last_name, age=None):
                person = {"first": first_name, "last": last_name}
                if age is not None:
                    person["age"] = age
                return person


            person = build_person("jean", "hooker", age=21)
            print(person)
            """
        ),
        markdown(
            """
            ## 4. 函数与交互输入

            下面保留原文件“函数 + `while` + `input()`”的教学目的，但只定义函数，不在自动执行时调用。
            """
        ),
        code(
            """
            def interactive_full_name():
                while True:
                    print("\\nEnter your name; enter q to quit.")
                    first_name = input("First name: ")
                    if first_name == "q":
                        break
                    last_name = input("Last name: ")
                    if last_name == "q":
                        break
                    print("Hello,", format_name(first_name, last_name))
            """
        ),
        markdown(
            """
            ## 5. 传递列表
            """
        ),
        code(
            """
            def greet_users(names):
                for name in names:
                    print(f"Hello, {name.title()}!")


            users = ["anna", "ben", "john"]
            greet_users(users)
            """
        ),
        markdown(
            """
            ## 6. 在函数中修改列表

            `pop()` 会修改传入的原列表。如果不希望原列表改变，可以传入切片副本 `designs[:]`。
            """
        ),
        code(
            """
            def make_models(unprinted_designs, completed_models):
                while unprinted_designs:
                    current_design = unprinted_designs.pop()
                    print(f"正在制作 {current_design}")
                    completed_models.append(current_design)


            original_designs = ["case", "robot", "phone"]
            completed_models = []
            make_models(original_designs[:], completed_models)
            print("原列表：", original_designs)
            print("完成列表：", completed_models)
            """
        ),
        markdown(
            """
            ## 7. 任意数量的位置实参：`*args`

            星号会把额外的位置实参收集为元组。
            """
        ),
        code(
            """
            def make_noodles(size, *toppings):
                print(f"份量：{size}")
                for topping in toppings:
                    print("配料：", topping)


            make_noodles(1, "egg")
            make_noodles(2, "egg", "pepper", "tofu", "cucumber")
            """
        ),
        markdown(
            """
            ## 8. 任意数量的关键字实参：`**kwargs`

            两个星号把额外的关键字实参收集为字典。
            原文件把 `profile` 函数名覆盖成了结果变量；修正版使用 `user_profile` 保存返回值。
            """
        ),
        code(
            """
            def build_profile(first_name, last_name, **user_info):
                user_info["first_name"] = first_name
                user_info["last_name"] = last_name
                return user_info


            user_profile = build_profile(
                "albert",
                "einstein",
                location="princeton",
                field="physics",
            )
            print(user_profile)
            """
        ),
        markdown(
            """
            ## 本章小结

            函数把任务封装成可复用单元。参数决定输入，`return` 决定输出。
            传入可变对象时，要明确函数是否允许修改原对象。
            """
        ),
    ]


def chapter_09() -> list[nbformat.NotebookNode]:
    sources = ["math_tools.py（全部，复制到 notebooks/support/）", "8.1函数.py（第 136～157 行）", "数.py（第 5 行）"]
    return [
        source_intro("09 模块与导入", sources, "`math_tools.py` 的教学副本由构建脚本生成到 `notebooks/support/`，避免依赖启动目录。"),
        markdown(
            """
            ## 学习目标

            - 理解模块就是可导入的 Python 文件。
            - 会使用 `import module`、`from module import name` 和 `as`。
            - 理解本地模块搜索路径，并能在克隆仓库后稳定运行。
            """
        ),
        markdown(
            """
            ## 1. 准备本地模块路径

            Notebook 可能从项目根目录或 `notebooks/` 启动。下面同时兼容两种工作目录，
            并把 `notebooks/support/` 放到当前内核的模块搜索路径前端。
            """
        ),
        code(
            """
            from pathlib import Path
            import sys

            current_directory = Path.cwd()
            if (current_directory / "support").is_dir():
                support_directory = current_directory / "support"
            else:
                support_directory = current_directory / "notebooks" / "support"

            if not support_directory.is_dir():
                raise FileNotFoundError(f"找不到辅助模块目录：{support_directory}")

            support_path = str(support_directory.resolve())
            if support_path not in sys.path:
                sys.path.insert(0, support_path)
            print("辅助模块目录：", support_directory.resolve())
            """
        ),
        markdown(
            """
            ## 2. 导入整个模块

            导入整个模块后，通过 `模块名.函数名` 调用。
            """
        ),
        code(
            """
            import math_tools

            print(math_tools.add(2, 3))
            print(math_tools.multiply(4, 5))
            """
        ),
        markdown(
            """
            ## 3. 导入指定函数

            只导入所需名称后，可以直接调用函数。
            """
        ),
        code(
            """
            from math_tools import add

            print(add(2, 3))
            """
        ),
        markdown(
            """
            ## 4. 使用别名

            `as` 能为模块或函数指定更短、更清晰的本地名称。
            """
        ),
        code(
            """
            import math_tools as mt
            from math_tools import multiply as mul

            print(mt.add(2, 3))
            print(mul(4, 5))
            """
        ),
        markdown(
            """
            ## 5. 标准库模块示例

            `this` 是 Python 标准库中的一个特殊模块。首次导入会输出 “The Zen of Python”。
            """
        ),
        code(
            """
            import this
            """
        ),
        markdown(
            """
            ## 本章小结

            模块帮助拆分和复用代码。导入本地模块时，文件位置和模块搜索路径必须明确；
            `import *` 容易污染命名空间，因此本章保留原注释含义但不把它作为推荐写法。
            """
        ),
    ]


def chapter_10() -> list[nbformat.NotebookNode]:
    sources = ["10.1.py（全部）"]
    return [
        source_intro("10 类、对象与继承", sources),
        markdown(
            """
            ## 学习目标

            - 理解类、对象、属性和方法。
            - 会用 `__init__()` 初始化实例。
            - 会读取和修改实例属性。
            - 会使用继承、`super()` 和方法重写。
            """
        ),
        markdown(
            """
            ## 1. 定义类并创建对象

            类是对象的模板。`self` 表示当前实例，`__init__()` 在创建实例时初始化属性。
            原文件注释把名称误写为 `__inif__`，正确拼写是 `__init__`。
            """
        ),
        code(
            """
            class Dog:
                def __init__(self, name, age):
                    self.name = name
                    self.age = age

                def sit(self):
                    print(f"{self.name} is now sitting.")

                def roll_over(self):
                    print(f"{self.name} rolled over.")


            my_dog = Dog("Willie", 6)
            print(my_dog.name)
            print(my_dog.age)
            my_dog.sit()
            my_dog.roll_over()
            """
        ),
        markdown(
            """
            ## 2. 类的属性和方法

            `Car` 把车辆信息和里程操作放在一起。描述字符串加入空格，避免原文件输出黏连。
            """
        ),
        code(
            """
            class Car:
                def __init__(self, make, model, year):
                    self.make = make
                    self.model = model
                    self.year = year
                    self.odometer_reading = 0

                def get_descriptive_name(self):
                    return f"{self.year} {self.make} {self.model}".title()

                def read_odometer(self):
                    print(f"此车已行驶 {self.odometer_reading} 千米")

                def update_odometer(self, mileage):
                    self.odometer_reading = mileage

                def increment_odometer(self, kilometers):
                    self.odometer_reading += kilometers

                def describe_gas_tank(self):
                    print("此车有传统燃油箱。")
            """
        ),
        markdown(
            """
            ## 3. 创建实例并修改属性

            属性可以直接修改，也可以通过方法修改。方法更适合集中检查规则。
            """
        ),
        code(
            """
            my_car = Car("audi", "a4", 2026)
            print(my_car.get_descriptive_name())
            my_car.read_odometer()

            my_car.odometer_reading = 23
            my_car.read_odometer()

            my_car.update_odometer(100)
            my_car.increment_odometer(50)
            my_car.read_odometer()
            """
        ),
        markdown(
            """
            ## 4. 继承与 `super()`

            子类会继承父类属性和方法。`super().__init__()` 调用父类初始化逻辑。
            类名按常见规范改为 `ElectricCar`，而不是带下划线的 `Elec_car`。
            """
        ),
        code(
            """
            class ElectricCar(Car):
                def __init__(self, make, model, year):
                    super().__init__(make, model, year)
                    self.battery_size = 75

                def describe_battery(self):
                    print(f"This car has a {self.battery_size}-kWh battery.")

                def describe_gas_tank(self):
                    print("电动车没有传统燃油箱。")


            electric_car = ElectricCar("byd", "qin", 2026)
            print(electric_car.get_descriptive_name())
            electric_car.describe_battery()
            electric_car.describe_gas_tank()
            """
        ),
        markdown(
            """
            ### 为什么补充父类方法

            原文件只在子类中定义 `gastank()`，父类没有同名方法，因此严格来说不是“方法重写”。
            修正版先在 `Car` 定义 `describe_gas_tank()`，再在 `ElectricCar` 中用同名方法重写，教学含义与代码行为一致。
            """
        ),
        markdown(
            """
            ## 练习

            创建一个继承自 `Car` 的混合动力汽车类，增加电池容量属性，并重写能源描述。
            """
        ),
        code(
            """
            class HybridCar(Car):
                def __init__(self, make, model, year, battery_size):
                    super().__init__(make, model, year)
                    self.battery_size = battery_size

                def describe_energy(self):
                    print(f"混合动力系统，电池容量 {self.battery_size} kWh。")


            hybrid_car = HybridCar("toyota", "prius", 2026, 8.8)
            print(hybrid_car.get_descriptive_name())
            hybrid_car.describe_energy()
            """
        ),
        markdown(
            """
            ## 本章小结

            类把数据和行为组织在一起；对象是类的实例；继承复用父类逻辑；方法重写让子类提供符合自身特点的行为。
            """
        ),
    ]


NOTEBOOK_PLAN = [
    {
        "filename": "01_Python基础变量与字符串.ipynb",
        "title": "Python 基础、变量与字符串",
        "sources": ["hello.py", "july7.py", "fullname.py", "数.py"],
        "build_cells": chapter_01,
    },
    {
        "filename": "02_列表的创建修改与组织.ipynb",
        "title": "列表的创建、修改与组织",
        "sources": ["3.1.py", "3.2.py", "3.3.py", "3.3prac.py", "3.3习题.py"],
        "build_cells": chapter_02,
    },
    {
        "filename": "03_for循环与数值列表.ipynb",
        "title": "for 循环与数值列表",
        "sources": ["4.1遍历.py", "4.1prac.py", "4.3数值列表.py", "4.3prac.py"],
        "build_cells": chapter_03,
    },
    {
        "filename": "04_列表切片复制与元组.ipynb",
        "title": "列表切片、复制与元组",
        "sources": ["4.4使用列表的一部分.py", "4.4prac.py", "4.5.py", "4.5prac.py"],
        "build_cells": chapter_04,
    },
    {
        "filename": "05_条件判断.ipynb",
        "title": "条件判断",
        "sources": ["5.1.py"],
        "build_cells": chapter_05,
    },
    {
        "filename": "06_字典集合与嵌套.ipynb",
        "title": "字典、集合与嵌套",
        "sources": ["6.1.py"],
        "build_cells": chapter_06,
    },
    {
        "filename": "07_用户输入与while循环.ipynb",
        "title": "用户输入与 while 循环",
        "sources": ["7.1.py"],
        "build_cells": chapter_07,
    },
    {
        "filename": "08_函数.ipynb",
        "title": "函数",
        "sources": ["8.1函数.py"],
        "build_cells": chapter_08,
    },
    {
        "filename": "09_模块与导入.ipynb",
        "title": "模块与导入",
        "sources": ["math_tools.py", "8.1函数.py", "数.py"],
        "build_cells": chapter_09,
    },
    {
        "filename": "10_类对象与继承.ipynb",
        "title": "类、对象与继承",
        "sources": ["10.1.py"],
        "build_cells": chapter_10,
    },
]


def build_notebook(plan: dict[str, object]) -> Path:
    """按显式知识映射生成单个 Notebook。"""
    sources = plan["sources"]
    assert isinstance(sources, list)
    for source_name in sources:
        assert isinstance(source_name, str)
        read_source(source_name)

    build_cells = plan["build_cells"]
    assert callable(build_cells)
    cells = build_cells()
    filename = str(plan["filename"])
    lesson_number = filename[:2]
    for index, cell in enumerate(cells, start=1):
        # nbformat 默认随机生成 cell id；固定 ID 可避免重复构建产生无意义差异。
        cell["id"] = f"lesson-{lesson_number}-cell-{index:03d}"

    notebook = nbformat.v4.new_notebook(
        cells=cells,
        metadata={
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3",
            },
            "language_info": {
                "name": "python",
                "version": "3",
                "mimetype": "text/x-python",
                "codemirror_mode": {"name": "ipython", "version": 3},
                "pygments_lexer": "ipython3",
                "nbconvert_exporter": "python",
                "file_extension": ".py",
            },
            "lesson": {
                "title": plan["title"],
                "sources": sources,
                "generated_by": "scripts/build_notebooks.py",
            },
        },
    )

    for cell in notebook.cells:
        if cell.cell_type == "code":
            cell.execution_count = None
            cell.outputs = []

    output_path = NOTEBOOK_DIR / filename
    nbformat.write(notebook, output_path)
    return output_path


def main() -> None:
    NOTEBOOK_DIR.mkdir(parents=True, exist_ok=True)
    SUPPORT_DIR.mkdir(parents=True, exist_ok=True)

    # 保留原模块关系：只读取根目录源文件，再生成 Notebook 专用副本。
    support_module = read_source("math_tools.py")
    (SUPPORT_DIR / "math_tools.py").write_text(support_module, encoding="utf-8")
    (SUPPORT_DIR / "__init__.py").write_text(
        '"""Notebook 教学示例所需的本地辅助模块。"""\n',
        encoding="utf-8",
    )

    expected_names = {str(plan["filename"]) for plan in NOTEBOOK_PLAN}
    for old_notebook in NOTEBOOK_DIR.glob("*.ipynb"):
        if old_notebook.name not in expected_names:
            raise RuntimeError(
                f"发现不在 NOTEBOOK_PLAN 中的 Notebook：{old_notebook.name}。"
                "为避免误删，请先人工确认。"
            )

    for plan in NOTEBOOK_PLAN:
        output_path = build_notebook(plan)
        print(f"已生成：{output_path.relative_to(ROOT)}")

    print(f"共生成 {len(NOTEBOOK_PLAN)} 个 Notebook。")


if __name__ == "__main__":
    main()
