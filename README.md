# JSONPlaceholder Posts 接口自动化测试
基于 Pytest + Requests 对 JSONPlaceholder 的 Posts 资源进行接口自动化测试练习，覆盖冒烟、正常路径、边界与异常参数场景。
## 技术栈

- Python 3
- Pytest（测试框架）
- Requests（HTTP 客户端）
- Allure（测试报告）

## 项目结构

```text
jsonplaceholder-api-test/
├── conftest.py          # 共享 fixture：Session 管理与 base_url
├── requirements.txt     # 依赖清单
├── tests/
│   └── test_posts.py    # Posts 接口测试用例
└── README.md

```markdown
## 运行方式

```bash
# 1. 安装依赖
pip install -r requirements.txt

# 2. 运行全部测试
pytest -v

# 3. 生成 Allure 报告（可选）
pytest --alluredir=reports/allure-results
allure serve reports/allure-results

```markdown
## 测试用例设计

| 场景类型 | 测试内容 | 预期结果 |
|---------|---------|---------|
| 冒烟 | GET `/posts/1` 确认接口可达 | 状态码 200 |
| 正常路径 | 校验返回体的 `id`、`userId`、`title` 字段 | `id` 等于 1，字段类型正确 |
| 边界 | GET `/posts/0`、`/posts/-1`、`/posts/99999` 等不存在的 id | 返回 404 或空对象 |
| 异常参数 | GET `/posts/abc` 非数字 id | 返回 404，服务端不崩溃 |

## 说明

本项目为个人学习与简历展示用途，被测接口为 JSONPlaceholder 公开测试 API，不会产生真实数据。